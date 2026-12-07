import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from enpe_tts import EnpeTTS

os.makedirs("demo_outputs", exist_ok=True)
tts = EnpeTTS(mode="turbo6")
script = "Merhaba! Ben Enpe AI Türkçe ses motoruyum, tamamen internetsiz çalışıyorum."

for voice in sorted(tts.voice_map.keys()):
    out_path = f"demo_outputs/{voice}.wav"
    tts.save(script, out_path, voice=voice)
    print(f"Generated: {out_path}")
