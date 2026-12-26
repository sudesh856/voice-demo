import json, sys, time
from pathlib import Path
import numpy as np
import sherpa_onnx
import soundfile as sf

MODEL = Path("vits-piper-en_US-libritts_r-medium")
OUT = Path("out")

def load():
    onnx = MODEL / "en_US-libritts_r-medium.onnx"
    if not onnx.is_file():
        sys.exit("Model not found. Run this from the voice-demo folder (Phase 1).")
    vits = sherpa_onnx.OfflineTtsVitsModelConfig(
        model=str(onnx), tokens=str(MODEL / "tokens.txt"),
        data_dir=str(MODEL / "espeak-ng-data"))
    config = sherpa_onnx.OfflineTtsConfig(
        model=sherpa_onnx.OfflineTtsModelConfig(vits=vits, num_threads=2))
    return sherpa_onnx.OfflineTts(config)

def speak(tts, text, speaker, speed=1.0, pitch=0):
    factor = 2 ** (pitch / 12)  # semitones to frequency ratio
    audio = tts.generate(text, sid=speaker, speed=speed / factor)
    samples = np.array(audio.samples, dtype=np.float32)
    positions = np.arange(0, len(samples), factor)  # resampling shifts pitch
    return np.interp(positions, np.arange(len(samples)), samples), audio.sample_rate

def save(name, samples, rate):
    sf.write(OUT / name, samples, rate, subtype="PCM_16")

def main():
    OUT.mkdir(exist_ok=True)
    tts = load()
    if sys.argv[1:] == ["audition"]:
        for sid in range(0, 120, 10):
            save(f"speaker_{sid}.wav", *speak(tts, "Stay close. The road is not safe.", sid))
        print("Saved 12 samples in the out folder.")
        return
    voices = json.loads(Path("voices.json").read_text(encoding="utf-8"))
    for name, v in voices.items():
        save(f"{name}_before.wav", *speak(tts, v["line"], v["speaker"]))
        start = time.perf_counter()
        samples, rate = speak(tts, v["line"], v["speaker"], v["speed"], v["pitch"])
        took = time.perf_counter() - start
        save(f"{name}_after.wav", samples, rate)
        print(f"{name}: {len(samples) / rate:.1f} s of audio made in {took:.2f} s")

if __name__ == "__main__":
    main()
