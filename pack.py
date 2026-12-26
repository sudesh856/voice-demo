import json, shutil
from pathlib import Path

SOURCE = Path("vits-piper-en_US-libritts_r-medium")
TARGET = Path("spoken-players-voicepack/engine/dist/voices-multi")

if not TARGET.parent.is_dir():
    raise SystemExit("Engine repo not found. Do the clone step in Phase 4 first.")

for name in json.loads(Path("voices.json").read_text(encoding="utf-8")):
    folder = TARGET / f"demo_{name}"
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copy(SOURCE / "en_US-libritts_r-medium.onnx", folder / "model.onnx")
    shutil.copy(SOURCE / "tokens.txt", folder / "tokens.txt")
    info = {"voice": "en-us", "n_speakers": 904, "sample_rate": 22050}
    (folder / "voice.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
    print("Made", folder)
