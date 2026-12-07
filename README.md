<p align="center">
  <img src="assets/logo.png" alt="Enpe AI Logo" width="128" style="border-radius: 24px;" />
</p>

<p align="center">
  <img src="assets/banner.svg" alt="Enpe AI TTS Banner" width="100%" />
</p>

<p align="center">
  <a href="https://colab.research.google.com/github/Enpeai/enpe-ai-tts/blob/main/examples/Enpe_AI_TTS_Colab.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/></a>
  <a href="https://huggingface.co/spaces/Enpeai/enpe-ai-tts-demo"><img src="https://img.shields.io/badge/%F0%9F%8E%AE%20Live%20Demo-100%25%20In--Browser-22c55e?style=for-the-badge" alt="Live Demo"/></a>
  <a href="https://huggingface.co/Enpeai/enpe-ai-tts"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20HuggingFace-Weights%20%2B%20ONNX-3b82f6?style=for-the-badge" alt="Hugging Face"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-f59e0b?style=for-the-badge" alt="License"/></a>
  <img src="https://img.shields.io/badge/Params-26.3M-8b5cf6?style=for-the-badge" alt="26.3M"/>
  <img src="https://img.shields.io/badge/CPU%20Speed-12.19x%20Realtime-06b6d4?style=for-the-badge" alt="12.19x CPU"/>
</p>

<p align="center">
  <b>Built from scratch by an independent developer from Türkiye — Enpe AI</b><br/>
  <i>Lightweight Multi-Speaker Turkish Neural TTS (26.3M • 9 Voices • 24 kHz • 100% Offline ONNX / Browser).</i>
</p>

---

## ✨ Key Highlights

| Feature | Details |
| :--- | :--- |
| 🌐 **100% Offline & In-Browser** | Runs directly inside your browser via **ONNX Runtime Web + pure JS Vocos ISTFT** — zero servers, zero queues, zero API fees. |
| ⚡ **Blazing Fast CPU Inference** | **Turbo6 (84 MB INT8)** runs **12.19× faster than realtime** (`RTF = 0.082`) on a standard 4-thread CPU. |
| 🎙️ **9 Turkish Studio Voices** | 5 Male (`erkek_1..5`) + 4 Female (`kadin_1..4`) trained from scratch with **OT-CFM Flow-Matching + AdaLN-DiT + Conformer + Numba MAS**. |
| 📦 **Included Model Formats** | FP32 Studio ONNX (`153 MB`), INT8 6-Step Sway Reflow Turbo ONNX (`84 MB`), and PyTorch `.pt` checkpoints. |
| ✅ **100% Commercial Friendly** | **Apache-2.0** license with **zero GPL / `espeak-ng` dependencies** (`normalizer-tr` + Vocos MIT + CC BY 4.0 datasets). |

---

## 🎮 Live In-Browser Demo (Zero Setup, 100% Free!)

> 👉 **[Launch Enpe AI TTS Live Demo on Hugging Face Spaces](https://huggingface.co/spaces/Enpeai/enpe-ai-tts-demo)**

---

## 🎧 1-Minute Studio Voice Showcase (Play Directly or Auto-Download!)

*(Click **▶ Play in Browser** to listen immediately, or **⬇️ Download WAV** for direct download. Showcase script: [`vitrin_metni.txt`](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/vitrin_metni.txt?download=))*

| Voice | ID | 1-Minute Studio Showcase (Direct Play & Auto Download) |
| :--- | :---: | :--- |
| 👩 Female 1 ⭐ **3.72 UTMOS22** | `kadin_1` | [▶ Play in Browser](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_kadin_1_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (4.0 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_kadin_1_1dk.wav?download=) |
| 👨 Male 4 ⭐ **3.58 Turbo6** | `erkek_4` | [▶ Play in Browser](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_4_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (4.0 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_4_1dk.wav?download=) |
| 👨 Male 3 | `erkek_3` | [▶ Play in Browser](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_3_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.9 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_3_1dk.wav?download=) |
| 👨 Male 2 | `erkek_2` | [▶ Play in Browser](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_2_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (4.0 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_2_1dk.wav?download=) |
| 👨 Male 1 | `erkek_1` | [▶ Play in Browser](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_1_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.7 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_1_1dk.wav?download=) |
| 👩 Female 4 | `kadin_4` | [▶ Play in Browser](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_kadin_4_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.8 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_kadin_4_1dk.wav?download=) |
| 👩 Female 2 | `kadin_2` | [▶ Play in Browser](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_kadin_2_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.8 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_kadin_2_1dk.wav?download=) |
| 👨 Male 5 | `erkek_5` | [▶ Play in Browser](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_5_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.6 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_5_1dk.wav?download=) |
| 👩 Female 3 | `kadin_3` | [▶ Play in Browser](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_kadin_3_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (4.0 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_kadin_3_1dk.wav?download=) |

---

## 📊 Official `Freya-TR-Eval` Benchmark (495 Turkish Sentences)

Evaluated across all **495 sentences of `freyavoice/freya-tr-eval`** using `tarepan/SpeechMOS:v1.2.0` (**UTMOS22**) and full-band 16 kHz `openai/whisper-large-v3` (**WER / CER**) running strictly on **CPU ONNX (4 threads, no GPU)**:

| Variant | Voice Evaluated | Size | UTMOS22 (495) ↑ | WER ↓ | CER ↓ | Clean Sentences ↑ | CPU Speed (RTF) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Enpe AI TTS Studio** *(16-step FP32)* | Female 1 (`id=1234`) | 153 MB | **`3.7189`** | **`2.89%`** | **`0.62%`** | **`81.62%`** | **`2.79×`** (`0.358`) |
| **Enpe AI TTS Turbo6** *(6-step Sway INT8)* | Male 4 (`id=435`) | **84 MB** | **`3.5842`** | **`3.02%`** | **`0.70%`** | **`81.62%`** | **`12.19×`** (`0.082`) |

### Global Turkish TTS Comparison (Open-Weight & Cloud Models — `Freya-TR-Eval`)

| Model | Params / Size | Voices | UTMOS22 ↑ | WER ↓ | Offline Browser | License / Access |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Yazgı-TTS-1 (`male-01`) | 81M *(613 MB)* | 8 voices | **4.01** | **0.90%** | No (PyTorch) | Apache-2.0 |
| Trendyol-TTS | 2.38B | Multi | 3.82 | 1.16% | No (Heavy GPU) | Open (Research) |
| MMS-TTS (Meta) | 36.3M | 1 voice | 3.79 | 6.38% | Yes | CC BY-NC (Non-commercial) |
| **🏆 Enpe AI TTS Studio** | **26.3M** *(153 MB)* | **9 voices** | **3.7189** | **2.89%** | **Yes (Browser)** | **Apache-2.0 (0 GPL)** |
| Piper (Turkish) | ~16M | 1 / file | 3.71 | 3.41% | Yes (WASM) | GPL-3.0 (`espeak-ng`) |
| Alania-2 | 488M | 11 voices | 3.66–3.67 | 1.15–1.51% | No (API) | Closed API |
| Google Gemini 3.8 Flash-Lite TTS | Cloud | Multi | 3.63 | 1.34% | No (Cloud) | Closed API |
| **⚡ Enpe AI TTS Turbo6** | **26.3M** *(84 MB INT8)* | **9 voices** | **3.5842** | **3.02%** | **Yes (Browser)** | **Apache-2.0 (0 GPL)** |
| Google Gemini 3.8 Flash TTS | Cloud | Multi | 3.53 | 1.23% | No (Cloud) | Closed API |
| Anka TTS | 336M | 1 voice | 3.52 | 1.42% | No | Open |
| Chatterbox Multilingual | 801M | Multi | 3.51 | 1.91% | Heavy | Open |
| ElevenLabs v4 | Cloud | Multi | ~3.30* | 1.43% | No (Cloud) | Closed API |
| EMA Lightning | 8.6M | 1 voice | 3.30 | 1.04% | Yes (ONNX) | Apache-2.0 |
| Antalia-2 Mini | 7.6M | 1 voice | 3.18 | 1.09% | Yes (ONNX) | Apache-2.0 |
| XTTS-v2 | ~470M | Multi | ~2.97 | 3.67% | No | CPML (Non-commercial) |
| Okur v1.0 | 9.8M | 1 voice | 2.93 | 1.81% | Yes (WASM) | Apache-2.0 / CC BY 4.0 |

*Methodology note: Reference scores for external systems are cited from published `Freya-TR-Eval` evaluations (PatientDesk AI, Yazgı-TTS-1, EMA Lightning, and Okur model cards; ElevenLabs v4 UTMOS ~3.30\* as reported in the EMA Lightning benchmark card). Some external evaluations use 8 kHz-downsampled faster-whisper for WER, whereas Enpe AI TTS was evaluated directly at full-band 16 kHz with `openai/whisper-large-v3`.*

---

## 🏗️ Architecture Pipeline

```mermaid
flowchart LR
    A["Turkish Text"] --> B["normalizer-tr + Circumflex Dict (42 vocab)"]
    B --> C["6L Conformer Encoder (d=256)"]
    S["Speaker ID (9 Voices)"] --> C
    C --> D["Detached 3L Conv Duration Predictor"]
    C --> E["Prior Mel Projection (100-bin)"]
    D --> F["Numba MAS Length Regulator"]
    E --> F
    F --> G["7L AdaLN-Zero Conv-DiT Flow Matcher (d=384)<br/>Reflow Turbo6 (s=-0.7, CFG 1.0) / Studio (16-step, CFG 2.0)"]
    S --> G
    G --> H["Vocos 24 kHz Vocoder (MIT)"]
    H --> I["24 kHz Studio WAV"]
```

---

## 🚀 Quick Start (Python — No GPU & No PyTorch Required!)

### 1. One-Line Install
```bash
pip install git+https://github.com/Enpeai/enpe-ai-tts.git
```
*(Or clone locally: `git clone https://github.com/Enpeai/enpe-ai-tts.git && cd enpe-ai-tts && pip install -r requirements.txt`)*

### 2. Command Line Usage (CLI)
```bash
python enpe_tts.py --text "Merhaba! Ben Enpe AI Türkçe ses motoruyum, tamamen internetsiz çalışıyorum." --voice kadin_1 --mode turbo6 --out output.wav
```

### 3. Python API
```python
from enpe_tts import EnpeTTS

# Automatically downloads & caches 84 MB INT8 ONNX from Hugging Face
tts = EnpeTTS(mode="turbo6")  # Use mode="studio" for 16-step FP32 (UTMOS 3.7189)

tts.save(
    "İstanbul Boğazı'nda güneş batarken martı sesleri şehrin uğultusuna karışıyor.",
    "istanbul.wav",
    voice="erkek_4",
)
```

### 4. Generate All 9 Voices Locally
```bash
python examples/demo_9_voices.py
```

---

## 📜 License, Dataset Attributions & Ethical Notice

Model weights and inference code are released under the **Apache-2.0 License** ([`LICENSE`](LICENSE)). This project contains **zero GPL-3.0 or CC BY-SA components** (`NOTICE`):

1. `cloud0day3/antalia-voice-corpus` (**CC BY 4.0**)
2. `alperiox/alania-tr-250h-24k` (**CC BY 4.0 derivative**, strictly the `cc-by` subset only; no `cc-by-sa` data was used)
3. `charactr/vocos-mel-24khz` (**MIT License**)
4. `normalizer-tr` by Erdem Tuna (**Apache-2.0 License**)

⚠️ **AI & Ethical Use Notice:** All audio produced by this model is **AI-generated synthetic speech**. Impersonation, fraud, deception, or unauthorized voice misuse is strictly prohibited.

---

## 💼 Commercial / Custom Voices & Next-Gen Enpe Pro

Interested in custom brand voices, next-generation **Enpe Pro** models (multi-emotion, bilingual, voice cloning, 48 kHz studio mode), or on-premise/API licensing?
Reach out via **[Hugging Face Discussions](https://huggingface.co/Enpeai/enpe-ai-tts/discussions)**.

<p align="center">
  ⭐ <b>If you find Enpe AI TTS useful, please star this repository!</b> ⭐
</p>
