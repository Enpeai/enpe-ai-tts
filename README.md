<p align="center">
  <img src="assets/banner.svg" alt="Enpe AI TTS Afişi" width="100%" />
</p>

<p align="center">
  <a href="https://huggingface.co/spaces/Enpeai/enpe-ai-tts-demo"><img src="https://img.shields.io/badge/%F0%9F%8E%AE%20Canl%C4%B1%20Demo-%25100%20%C4%B0nternetsiz%20Taray%C4%B1c%C4%B1-22c55e?style=for-the-badge" alt="Canlı Demo"/></a>
  <a href="https://huggingface.co/Enpeai/enpe-ai-tts"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20Model%20Dosyalar%C4%B1-ONNX%20%2B%20PyTorch-3b82f6?style=for-the-badge" alt="Hugging Face"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Lisans-Apache--2.0-f59e0b?style=for-the-badge" alt="Lisans"/></a>
  <img src="https://img.shields.io/badge/Parametre-26.3M-8b5cf6?style=for-the-badge" alt="26.3M"/>
  <img src="https://img.shields.io/badge/CPU%20H%C4%B1z%C4%B1-12.19x%20Canl%C4%B1-06b6d4?style=for-the-badge" alt="12.19x CPU"/>
</p>

<p align="center">
  <b>Türkiye'den bağımsız bir geliştirici tarafından sıfırdan eğitilmiştir — Enpe AI</b><br/>
  <i>Tarayıcıda ve normal işlemcide (CPU) %100 internetsiz çalışan, 84 MB boyutunda açık kaynak Türkçe yapay zeka ses motoru.</i>
</p>

---

## ✨ Öne Çıkan Özellikler

| Özellik | Açıklama |
| :--- | :--- |
| 🌐 **%100 İnternetsiz & Tarayıcı İçi** | Sunucu veya API bağlantısı olmadan doğrudan Chrome/Safari üzerinde ONNX Runtime Web ile çalışır. |
| ⚡ **CPU'da 12.19× Canlı Hız** | **Turbo6 INT8 (84 MB)** sürümü, 4 çekirdekli standart bir CPU'da gerçek zamanlıdan **12.19 kat hızlı** (`RTF = 0.082`) ses üretir. |
| 🎙️ **9 Türkçe Stüdyo Sesi** | 5 erkek (`erkek_1..5`) ve 4 kadın (`kadin_1..4`) olmak üzere 9 farklı **24 kHz** ses sunar. |
| 🧠 **Conformer-DiT Akış Eşleme** | 6 katmanlı Conformer Kodlayıcı + 3 katmanlı Süre Tahmincisi + 7 katmanlı AdaLN-Zero Conv-DiT Kod Çözücü (26.3M). |
| ✅ **Ticari Kullanıma Tam Uygun** | Model ve kodlar **Apache-2.0**, ses sentezleyici **MIT**, eğitim verileri **CC BY 4.0** lisanslıdır. |

---

## 🎮 Kurulumsuz Canlı Tarayıcı Demosu

> 👉 **[Hugging Face Spaces Üzerinden 10 Saniyede Hemen Dene](https://huggingface.co/spaces/Enpeai/enpe-ai-tts-demo)**

---

## 🎧 9 Sesin Tamamının 1 Dakikalık Örnek Kayıtları (`24 kHz Studio`)

Tüm sesler doğrudan `Enpe AI TTS Studio (16 adım)` ile üretilmiş **1'er dakikalık kesintisiz örneklerdir** (`ornek_sesler/` klasörü):

| Ses Kimliği | Ses Adı | Desteklenen Modlar | 1 Dakikalık Orijinal Kayıt |
| :--- | :--- | :---: | :--- |
| `erkek_1` | Erkek 1 (Erkek) | `turbo6` & `studio` | [🎧 1 Dakikalık Kaydı Dinle / İndir](ornek_sesler/enpe_studio_erkek_1_1dk.wav) (3.7 MB) |
| `erkek_2` | Erkek 2 (Erkek) | `turbo6` & `studio` | [🎧 1 Dakikalık Kaydı Dinle / İndir](ornek_sesler/enpe_studio_erkek_2_1dk.wav) (4.0 MB) |
| `erkek_3` | Erkek 3 (Erkek) | `turbo6` & `studio` | [🎧 1 Dakikalık Kaydı Dinle / İndir](ornek_sesler/enpe_studio_erkek_3_1dk.wav) (3.9 MB) |
| `erkek_4` | Erkek 4 (Erkek) | `turbo6` & `studio` | [🎧 1 Dakikalık Kaydı Dinle / İndir](ornek_sesler/enpe_studio_erkek_4_1dk.wav) (4.0 MB) |
| `erkek_5` | Erkek 5 (Erkek) | `turbo6` & `studio` | [🎧 1 Dakikalık Kaydı Dinle / İndir](ornek_sesler/enpe_studio_erkek_5_1dk.wav) (3.6 MB) |
| `kadin_1` | Kadın 1 (Kadın) | `turbo6` & `studio` | [🎧 1 Dakikalık Kaydı Dinle / İndir](ornek_sesler/enpe_studio_kadin_1_1dk.wav) (4.0 MB) |
| `kadin_2` | Kadın 2 (Kadın) | `turbo6` & `studio` | [🎧 1 Dakikalık Kaydı Dinle / İndir](ornek_sesler/enpe_studio_kadin_2_1dk.wav) (3.8 MB) |
| `kadin_3` | Kadın 3 (Kadın) | `turbo6` & `studio` | [🎧 1 Dakikalık Kaydı Dinle / İndir](ornek_sesler/enpe_studio_kadin_3_1dk.wav) (4.0 MB) |
| `kadin_4` | Kadın 4 (Kadın) | `turbo6` & `studio` | [🎧 1 Dakikalık Kaydı Dinle / İndir](ornek_sesler/enpe_studio_kadin_4_1dk.wav) (3.8 MB) |

> 📄 Örneklerin okuduğu ortak metin: [`ornek_sesler/vitrin_metni.txt`](ornek_sesler/vitrin_metni.txt)

---

## 📊 Resmî 495 Cümle `Freya-TR-Eval` Karşılaştırma Sonuçları

`freyavoice/freya-tr-eval` veri setinin **495 cümlesinin tamamında** **SpeechMOS (`utmos22_strong`)** ve **16 kHz `openai/whisper-large-v3`** ile 4 çekirdek CPU üzerinde ölçülmüştür:

| Model | Boyut / Parametre | UTMOS22 ↑ | WER ↓ | CER ↓ | Hatasız Cümle ↑ | Hız |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **🔥 Enpe AI TTS Studio (16 adım FP32)** | **26.3M / 153 MB** | **3.719** | **2.89%** | **0.62%** | **81.62%** | 2.79× CPU |
| **⚡ Enpe AI TTS Turbo6 (6 adım INT8)** | **26.3M / 84 MB** | **3.584** | 3.02% | 0.70% | 81.62% | **12.19× CPU** |
| *Alania-2* | 488M *(18× büyük)* | 3.67 | %1.15–1.51 | — | — | GPU |
| *Gemini 3.8 Flash* | Bulut API | 3.52–3.61 | %1.23 | — | — | Bulut |
| *ElevenLabs v4* | Bulut API | 3.30 | %1.43 | — | — | Bulut |
| *EMA Lightning* | 8.6M *(tek ses)* | 3.30 | %0.92–1.04 | — | — | CPU |

---

## 🏗️ Model Mimari Akışı

```mermaid
flowchart LR
    A["Türkçe Metin"] --> B["Karakter Sözlüğü (42 token)"]
    B --> C["6 Katman Conformer Kodlayıcı (d=256)"]
    S["Ses Kimliği (9 Ses)"] --> C
    C --> D["3 Katman Evrişimli Süre Tahmincisi"]
    C --> E["Ön Mel Tahmini (100 kanal)"]
    D --> F["Uzunluk Düzenleyici"]
    E --> F
    F --> G["7 Katman AdaLN-Zero Conv-DiT Akış Eşleme (d=384)<br/>6 Adım Turbo / 16 Adım Stüdyo Örnekleme"]
    S --> G
    G --> H["Vocos 24 kHz Ses Sentezleyici (MIT)"]
    H --> I["24 kHz Stüdyo WAV"]
```

---

## 🚀 Hızlı Başlangıç (Python — Ekran Kartı ve PyTorch Gerektirmez!)

### 1. Kurulum
```bash
git clone https://github.com/Enpeai/enpe-ai-tts.git
cd enpe-ai-tts
pip install -r requirements.txt
```

### 2. Komut Satırından Ses Üretme
```bash
python enpe_tts.py --text "Merhaba! Ben Enpe AI Türkçe ses motoruyum, tamamen internetsiz çalışıyorum." --voice kadin_1 --mode turbo6 --out merhaba.wav
```

### 3. Python İçinden Kullanım
```python
from enpe_tts import EnpeTTS

# Hugging Face üzerinden 84 MB INT8 ONNX dosyalarını bir kez indirir ve önbelleğe alır
tts = EnpeTTS(mode="turbo6")  # En yüksek ses netliği için mode="studio" seçebilirsiniz

tts.save(
    "İstanbul Boğazı'nda güneş batarken martı sesleri şehrin uğultusuna karışıyor.",
    "istanbul.wav",
    voice="erkek_5",
)
```

### 4. Tek Komutla 9 Sesin Tamamını Üretme
```bash
python examples/demo_9_voices.py
```

---

## 📜 Lisans ve Atıflar

Proje **Apache License 2.0** ile lisanslanmıştır. Ücretli/ticari yazılımlarda kullanım ve kullanıcı cihazlarına çevrimdışı dağıtım [`NOTICE`](NOTICE) dosyasındaki atıflar korunduğu sürece tamamen serbesttir:

- **Model Ağırlıkları ve Kodlar:** `Enpe AI` (Apache-2.0) — [Hugging Face Sayfası](https://huggingface.co/Enpeai/enpe-ai-tts)
- **Ses Sentezleyici (Vocoder):** `charactr/vocos-mel-24khz` (MIT)
- **Metin Düzenleyici:** `normalizer-tr` (Apache-2.0)
- **Eğitim Veri Setleri:** `antalia-voice-corpus` (CC BY 4.0), `alania-tr-250h-24k` (CC BY 4.0)

---

## 💼 Kurumsal / Özel Ses ve Yeni Nesil Enpe Pro Talepleri

Markanıza özel ses eğitimi, çoklu duygu/İngilizce/ses klonlama destekli yeni nesil **Enpe Pro** modelleri veya kurumsal lisanslama için **[Hugging Face Tartışma Sayfasından](https://huggingface.co/Enpeai/enpe-ai-tts/discussions)** ulaşabilirsiniz.

<p align="center">
  ⭐ <b>Projeyi faydalı bulduysanız sağ üstten yıldız (Star) vermeyi unutmayın!</b> ⭐
</p>
