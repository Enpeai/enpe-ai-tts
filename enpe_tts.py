import re, json, math, argparse
import numpy as np
import soundfile as sf
import onnxruntime as ort
from huggingface_hub import hf_hub_download

REPO_ID = "Enpeai/enpe-ai-tts"

def _vocos_istft(mag: np.ndarray, cos_p: np.ndarray, sin_p: np.ndarray, n_fft: int = 1024, hop: int = 256) -> np.ndarray:
    """Saf NumPy Vocos iSTFT: (1, 513, T) -> 24 kHz float32 ses dalgası."""
    real_s = (mag * cos_p).T
    imag_s = (mag * sin_p).T
    T = real_s.shape[0]
    S = real_s + 1j * imag_s
    frames = np.fft.irfft(S, n=n_fft, axis=-1).astype(np.float32)
    win = (0.5 * (1.0 - np.cos(2.0 * np.pi * np.arange(n_fft) / n_fft))).astype(np.float32)
    out_len = (T - 1) * hop + n_fft
    y = np.zeros(out_len, dtype=np.float32)
    wsum = np.zeros(out_len, dtype=np.float32)
    w2 = win * win
    for t in range(T):
        pos = t * hop
        y[pos:pos + n_fft] += frames[t] * win
        wsum[pos:pos + n_fft] += w2
    mask = wsum > 1e-8
    y[mask] /= wsum[mask]
    pad = n_fft // 2
    return np.clip(y[pad:out_len - pad], -0.98, 0.98)

class EnpeTTS:
    """Enpe AI TTS v1.0 (26.3M, 24 kHz, 9 Türkçe ses) hafif CPU ONNX motoru."""

    def __init__(self, mode: str = "turbo6", threads: int = 4):
        sub = "onnx_turbo_6adim" if mode == "turbo6" else "onnx_studio"
        p_cfg = hf_hub_download(REPO_ID, f"{sub}/config.json")
        p_enc = hf_hub_download(REPO_ID, f"{sub}/encoder.onnx")
        p_dec = hf_hub_download(REPO_ID, f"{sub}/decoder_step.onnx")
        p_voc = hf_hub_download(REPO_ID, f"{sub}/vocos_spec.onnx")

        with open(p_cfg, "r", encoding="utf-8") as f:
            self.cfg = json.load(f)

        self.c2i = {c: i for i, c in enumerate(self.cfg["vocab"])}
        self.voice_map = self.cfg["voice_map"]
        self.mel_mean = np.array(self.cfg["mel_mean"], dtype=np.float32).reshape(100, 1)
        self.mel_std  = np.array(self.cfg["mel_std"],  dtype=np.float32).reshape(100, 1)
        self.steps    = int(self.cfg.get("recommended_steps", 6 if mode == "turbo6" else 16))
        self.cfg_s    = float(self.cfg.get("recommended_cfg", 2.0))
        self.sway_s   = float(self.cfg.get("sway_s", -0.7))
        self.sr       = int(self.cfg.get("sample_rate", 24000))

        so = ort.SessionOptions()
        so.intra_op_num_threads = threads
        so.inter_op_num_threads = 1
        self.s_enc = ort.InferenceSession(p_enc, sess_options=so, providers=["CPUExecutionProvider"])
        self.s_dec = ort.InferenceSession(p_dec, sess_options=so, providers=["CPUExecutionProvider"])
        self.s_voc = ort.InferenceSession(p_voc, sess_options=so, providers=["CPUExecutionProvider"])

    def _encode_text(self, text: str) -> np.ndarray:
        t = text.strip().replace("İ", "i").replace("I", "ı").lower()
        t = re.sub(r"\s+", " ", t).strip()
        ids = [self.c2i.get(ch, 1) for ch in t]
        return np.array([ids if ids else [1, 1]], dtype=np.int64)

    def synthesize(self, text: str, voice: str = "kadin_1", steps: int = None, cfg_scale: float = None, speed: float = 1.0, seed: int = 42) -> np.ndarray:
        if voice not in self.voice_map:
            raise ValueError(f"Bilinmeyen ses '{voice}'. Geçerli sesler: {list(self.voice_map.keys())}")
        np.random.seed(seed)
        n_steps = steps or self.steps
        cfg_val = cfg_scale if cfg_scale is not None else self.cfg_s

        tokens = self._encode_text(text)
        spk_id = np.array([int(self.voice_map[voice])], dtype=np.int64)
        mu_x, log_dur, spk_dec = self.s_enc.run(None, {"tokens": tokens, "spk_id": spk_id})

        dur = np.maximum(np.round(np.exp(log_dur[0]) / max(speed, 0.25)), 1).astype(np.int64)
        mu_y = np.repeat(mu_x[0], dur, axis=0).T[None, :, :].astype(np.float32)
        T = mu_y.shape[2]

        x = np.random.randn(1, 100, T).astype(np.float32)
        u = np.linspace(0.0, 1.0, n_steps + 1, dtype=np.float32)
        ts = u + self.sway_s * (np.cos(math.pi * 0.5 * u) - 1.0 + u)
        ts[0], ts[-1] = 0.0, 1.0

        mu_z, spk_z = np.zeros_like(mu_y), np.zeros_like(spk_dec)
        for i in range(n_steps):
            tc, dt = np.array([ts[i]], dtype=np.float32), float(ts[i + 1] - ts[i])
            vc = self.s_dec.run(None, {"x_t": x, "mu_y": mu_y, "t": tc, "spk_dec": spk_dec})[0]
            vu = self.s_dec.run(None, {"x_t": x, "mu_y": mu_z, "t": tc, "spk_dec": spk_z})[0]
            x = x + dt * (vu + cfg_val * (vc - vu))

        mel = np.clip(x[0], -6.0, 6.0) * self.mel_std + self.mel_mean
        voc_outs = self.s_voc.run(None, {"mel": mel[None, :, :].astype(np.float32)})
        if len(voc_outs) == 3:
            mag, cos_p, sin_p = voc_outs[0][0], voc_outs[1][0], voc_outs[2][0]
            return _vocos_istft(mag, cos_p, sin_p)
        return np.clip(voc_outs[0].flatten(), -0.98, 0.98).astype(np.float32)

    def save(self, text: str, out_path: str, voice: str = "kadin_1", **kwargs):
        wav = self.synthesize(text, voice=voice, **kwargs)
        sf.write(out_path, wav, self.sr)
        return out_path

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", required=True)
    ap.add_argument("--voice", default="kadin_1")
    ap.add_argument("--mode", default="turbo6", choices=["turbo6", "studio"])
    ap.add_argument("--out", default="cikti.wav")
    args = ap.parse_args()
    tts = EnpeTTS(mode=args.mode)
    tts.save(args.text, args.out, voice=args.voice)
    print(f"Kaydedildi: {args.out}")
