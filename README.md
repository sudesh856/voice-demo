# Local fantasy TTS voice prototype

This project is a small Windows sample that creates three fantasy-style voices from one Piper TTS model: human, dwarf, and orc. It uses the `en_US-libritts_r-medium` ONNX model locally through sherpa-onnx 1.13.8.

This repository is for application and demonstration purposes. It does not train a model, clone a voice, provide an installer, or integrate with a game.

## Project status

| Item | Status |
|---|---|
| Python 3.12 environment | Verified on Windows |
| Piper model download | Verified |
| Local sherpa-onnx synthesis | Verified |
| Before and after WAV files | Generated in `out/` |
| Speaker audition WAV files | Generated in `out/` |
| Windows SAPI 5 stretch test | Verified with the three demo voices |
| 60 to 90 second demo video | [Watch the demo](https://youtu.be/rYsgQQY8Hks) |

The generated WAV files and model weights are intentionally not included in the public repository.

## Voices

| Character | Speaker ID | Speed | Pitch |
|---|---:|---:|---:|
| Human | 10 | 1.00 | 0 semitones |
| Dwarf | 45 | 1.05 | -2 semitones |
| Orc | 92 | 0.90 | -4 semitones |

The speed and pitch values are in `voices.json`. Pitch changes are applied by resampling the generated audio. This moves pitch and formants together, so extreme values can sound artificial.

## Requirements

- Windows 10 or 11, 64-bit
- Python 3.12
- Internet access for the initial model download

The stretch SAPI test additionally used Rust, Visual Studio 2022 Build Tools, and the external `spoken-players-voicepack` repository.

## Setup

Open PowerShell in the project folder.

```powershell
py -3.12 -m venv venv
.\venv\Scripts\python -m pip install sherpa-onnx==1.13.8 soundfile numpy
```

Download and extract the model:

```powershell
curl.exe -L -o model.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-en_US-libritts_r-medium.tar.bz2
tar -xf model.tar.bz2
```

The model folder must contain:

- `en_US-libritts_r-medium.onnx`
- `tokens.txt`
- `espeak-ng-data`

## Generate voices

Listen to the current auditions:

```powershell
.\venv\Scripts\python tts.py
```

This creates `human_before.wav`, `human_after.wav`, `dwarf_before.wav`, `dwarf_after.wav`, `orc_before.wav`, and `orc_after.wav` in `out/`.

To generate auditions for speaker IDs 0 through 110:

```powershell
.\venv\Scripts\python tts.py audition
```

The local SAPI stretch test is documented in `pack.py`. It expects a clone of `https://github.com/f-rolf/spoken-players-voicepack` at `spoken-players-voicepack/`.

## Files

- `tts.py`: loads the model and generates WAV files.
- `voices.json`: character lines, speaker IDs, speed, and pitch settings.
- `pack.py`: prepares the three demo voice folders for the external SAPI engine.
- `LICENSES.md`: model and dataset provenance, attribution, and open licensing risks.
- `.gitignore`: local environments, model weights, archives, generated audio, build output, and sensitive files.

## Windows SAPI test

The stretch test was completed with all three runtime speaker IDs:

- Human: speaker 10
- Dwarf: speaker 45
- Orc: speaker 92

The external engine build produced the DLL and all three test runs generated plain, pitch-up, pitch-down, and fast WAV variants before test cleanup.

## Licensing

Read [LICENSES.md](LICENSES.md) before reuse or redistribution. The project does not claim that the voices are commercially safe.
