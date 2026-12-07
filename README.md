<p align="center">
  <img src="assets/logo.png" alt="Enpe AI Logo" width="128" style="border-radius: 24px;" />
</p>

<p align="center">
  <img src="assets/banner.svg" alt="Enpe AI TTS Banner" width="100%" />
</p>

<p align="center">
  <a href="https://huggingface.co/spaces/Enpeai/enpe-ai-tts-demo"><img src="https://img.shields.io/badge/%F0%9F%8E%AE%20Live%20Demo-100%25%20In--Browser-22c55e?style=for-the-badge" alt="Live Demo"/></a>
  <a href="https://huggingface.co/Enpeai/enpe-ai-tts"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20Weights-ONNX%20%2B%20PyTorch-3b82f6?style=for-the-badge" alt="Hugging Face"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-f59e0b?style=for-the-badge" alt="License"/></a>
  <img src="https://img.shields.io/badge/Params-26.3M-8b5cf6?style=for-the-badge" alt="26.3M"/>
  <img src="https://img.shields.io/badge/CPU%20Speed-12.19x%20Realtime-06b6d4?style=for-the-badge" alt="12.19x CPU"/>
</p>

<p align="center">
  <b>Built from scratch by an independent developer from Türkiye — Enpe AI</b><br/>
  <i>An 84 MB open-source Turkish neural TTS engine running 100% offline in the browser or on standard CPUs.</i>
</p>

---

## ✨ Key Highlights

| Feature | Details |
| :--- | :--- |
| 🌐 **100% Offline & In-Browser** | Runs completely locally in Chrome/Safari via ONNX Runtime Web — zero servers, zero API costs, zero privacy leaks. |
| ⚡ **Blazing Fast on CPU** | **12.19× faster than realtime** (`RTF = 0.082`) on a 4-thread CPU using **Turbo6 INT8 (84 MB)**. |
| 🎙️ **9 Turkish Studio Voices** | 5 male (`erkek_1..5`) + 4 female (`kadin_1..4`) crystal-clear **24 kHz** Turkish voices powered by Vocos. |
| 🧠 **Conformer-DiT Flow Matching** | 6-layer Conformer Encoder + 3-layer Conv Duration Predictor + 7-layer AdaLN-Zero Conv-DiT Decoder (26.3M params). |
| ✅ **100% Commercial Friendly** | **Apache-2.0** weights & code, **MIT** vocoder, **CC BY 4.0** training datasets — zero GPL, zero NC, zero SA. |

---

## 🎮 Try It Live Right Now (Zero Installation!)

> 👉 **[Launch 100% Offline In-Browser Demo on Hugging Face Spaces](https://huggingface.co/spaces/Enpeai/enpe-ai-tts-demo)**

---

## 🎧 1-Minute Studio Voice Samples (All 9 Turkish Voices — 24 kHz)

All 9 samples below were generated with `Enpe AI TTS Studio (16-step FP32)` using a continuous **1-minute Turkish showcase script** ([`vitrin_metni.txt`](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/vitrin_metni.txt?download=)):

| Voice ID | Gender | Modes | Direct Play & Auto Download (1-Minute Studio) |
| :--- | :---: | :---: | :--- |
| `erkek_1` | Male 1 | `turbo6` & `studio` | [▶ Play](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_1_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.7 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_1_1dk.wav?download=) |
| `erkek_2` | Male 2 | `turbo6` & `studio` | [▶ Play](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_2_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (4.0 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_2_1dk.wav?download=) |
| `erkek_3` | Male 3 | `turbo6` & `studio` | [▶ Play](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_3_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.9 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_3_1dk.wav?download=) |
| `erkek_4` | Male 4 | `turbo6` & `studio` | [▶ Play](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_4_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (4.0 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_4_1dk.wav?download=) |
| `erkek_5` | Male 5 | `turbo6` & `studio` | [▶ Play](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_erkek_5_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.6 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_erkek_5_1dk.wav?download=) |
| `kadin_1` | Female 1 | `turbo6` & `studio` | [▶ Play](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_kadin_1_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (4.0 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_kadin_1_1dk.wav?download=) |
| `kadin_2` | Female 2 | `turbo6` & `studio` | [▶ Play](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_kadin_2_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.8 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_kadin_2_1dk.wav?download=) |
| `kadin_3` | Female 3 | `turbo6` & `studio` | [▶ Play](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_kadin_3_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (4.0 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_kadin_3_1dk.wav?download=) |
| `kadin_4` | Female 4 | `turbo6` & `studio` | [▶ Play](https://huggingface.co/Enpeai/enpe-ai-tts/resolve/main/ornekler/enpe_studio_kadin_4_1dk.wav) &nbsp;•&nbsp; [⬇️ Download WAV (3.8 MB)](https://github.com/Enpeai/enpe-ai-tts/raw/main/ornek_sesler/enpe_studio_kadin_4_1dk.wav?download=) |

---

## 📊 Official 495-Sentence `Freya-TR-Eval` Benchmark

Evaluated across all **495 sentences** of `freyavoice/freya-tr-eval` using **SpeechMOS (`utmos22_strong`)** and **16 kHz `openai/whisper-large-v3`** on 4-thread CPU ONNX:

| Model | Params / Size | UTMOS22 ↑ | WER ↓ | CER ↓ | Exact Match ↑ | Speed |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **🔥 Enpe AI TTS Studio (16-step FP32)** | **26.3M / 153 MB** | **3.719** | **2.89%** | **0.62%** | **81.62%** | 2.79× CPU |
| **⚡ Enpe AI TTS Turbo6 (6-step INT8)** | **26.3M / 84 MB** | **3.584** | 3.02% | 0.70% | 81.62% | **12.19× CPU** |
| *Alania-2* | 488M *(18× larger)* | 3.67 | 1.15–1.51% | — | — | GPU |
| *Gemini 3.8 Flash* | Cloud API | 3.52–3.61 | 1.23% | — | — | Cloud |
| *ElevenLabs v4* | Cloud API | 3.30 | 1.43% | — | — | Cloud |
| *EMA Lightning* | 8.6M *(1 voice)* | 3.30 | 0.92–1.04% | — | — | CPU |

---

## 🏗️ Architecture Pipeline

```mermaid
flowchart LR
    A["Turkish Text"] --> B["Char Tokenizer (42 vocab)"]
    B --> C["6L Conformer Encoder (d=256)"]
    S["Speaker ID (9 Voices)"] --> C
    C --> D["3L Conv Duration Predictor"]
    C --> E["Prior Mel Projection (100-bin)"]
    D --> F["Length Regulator"]
    E --> F
    F --> G["7L AdaLN-Zero Conv-DiT Flow Matcher (d=384)<br/>6-step Turbo / 16-step Studio Sway Sampling"]
    S --> G
    G --> H["Vocos 24 kHz Vocoder (MIT)"]
    H --> I["24 kHz Studio WAV"]
```

---

## 🚀 Quick Start (Python — No GPU & No PyTorch Needed!)

### 1. Install Lightweight Dependencies
```bash
git clone https://github.com/Enpeai/enpe-ai-tts.git
cd enpe-ai-tts
pip install -r requirements.txt
```

### 2. Generate Speech from CLI
```bash
python enpe_tts.py --text "Merhaba! Ben Enpe AI Türkçe ses motoruyum, tamamen internetsiz çalışıyorum." --voice kadin_1 --mode turbo6 --out output.wav
```

### 3. Python API
```python
from enpe_tts import EnpeTTS

# Automatically downloads 84 MB INT8 ONNX from Hugging Face once & caches locally
tts = EnpeTTS(mode="turbo6")  # Use mode="studio" for 16-step FP32 (UTMOS 3.719)

tts.save(
    "İstanbul Boğazı'nda güneş batarken martı sesleri şehrin uğultusuna karışıyor.",
    "istanbul.wav",
    voice="erkek_5",
)
```

### 4. Generate All 9 Voices Locally
```bash
python examples/demo_9_voices.py
```

---

## 📜 License & Attributions

Licensed under the **Apache License 2.0** — commercial integration and offline redistribution are permitted while preserving the notices in [`NOTICE`](NOTICE):

- **Model Weights & Code:** `Enpe AI` (Apache-2.0) — [Hugging Face Model](https://huggingface.co/Enpeai/enpe-ai-tts)
- **Vocoder:** `charactr/vocos-mel-24khz` (MIT)
- **Text Normalizer:** `normalizer-tr` (Apache-2.0)
- **Datasets:** `antalia-voice-corpus` (CC BY 4.0), `alania-tr-250h-24k` (CC BY 4.0)

---

## 💼 Commercial / Custom Voices & Next-Gen Enpe Pro

Interested in custom brand voices, next-generation **Enpe Pro** models (multi-emotion, bilingual, voice cloning, 48 kHz studio mode), or on-premise/API licensing?
Reach out via **[Hugging Face Discussions](https://huggingface.co/Enpeai/enpe-ai-tts/discussions)**.

<p align="center">
  ⭐ <b>If you find Enpe AI TTS useful, please star this repository!</b> ⭐
</p>
