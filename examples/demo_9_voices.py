import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from enpe_tts import EnpeTTS

os.makedirs("demo_ciktilari", exist_ok=True)
tts = EnpeTTS(mode="turbo6")
metin = "Merhaba! Ben Enpe AI Türkçe ses motoruyum, tamamen internetsiz çalışıyorum."

for ses in sorted(tts.voice_map.keys()):
    cikti = f"demo_ciktilari/{ses}.wav"
    tts.save(metin, cikti, voice=ses)
    print(f"Üretildi: {cikti}")
