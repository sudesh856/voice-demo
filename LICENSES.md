# License and provenance

## Voice model

- Model: `en_US-libritts_r-medium`
- Format: Piper VITS ONNX
- Runtime: sherpa-onnx 1.13.8
- Language: en_US
- Medium quality
- 22,050 Hz
- 904 speakers
- The model card states that the model was fine-tuned from English lessac medium on `train-clean-360`.

Source: https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models

Model archive: `vits-piper-en_US-libritts_r-medium.tar.bz2`

## Dataset provenance

- Dataset: LibriTTS-R
- Dataset URL: http://www.openslr.org/141/
- Dataset license listed in the model card: Creative Commons Attribution 4.0 International (CC BY 4.0)
- Model card URL: included with the downloaded model archive

The dataset and model license details should be checked against the latest upstream package or official license text before commercial or public distribution. The model card alone does not provide a separate, explicit license for the ONNX model weights.

## Speaker settings

The values below are the runtime speaker IDs and effect settings used by this project.

| Character | Runtime speaker ID | LibriTTS-R dataset speaker ID | Speed | Pitch |
|---|---:|---:|---:|---:|
| Human | 10 | 3615 | 1.00 | 0 semitones |
| Dwarf | 45 | 5054 | 1.05 | -2 semitones |
| Orc | 92 | 1283 | 0.90 | -4 semitones |

The LibriTTS-R dataset speaker IDs were read from the model's `speaker_id_map` in `en_US-libritts_r-medium.onnx.json`.

## Character lines

- Human: `Stay close. The road to Stormwatch is not safe at night.`
- Dwarf: `Pour me another! We march when the barrel is empty.`
- Orc: `You dare enter our camp? Speak quickly, outsider.`

These are fictional demo lines written for this project. They are not voice recordings or transcripts from named actors.

## Attribution

Any use of the LibriTTS-R-derived model should include attribution that identifies LibriTTS-R and the dataset URL, and satisfies CC BY 4.0 attribution terms. This project also uses code and components from Piper, sherpa-onnx, ONNX Runtime, espeak-ng, and the external Spoken Players Voicepack. Their upstream license notices should be retained where applicable.

## Open licensing risks

- The model card identifies the LibriTTS-R dataset under CC BY 4.0, but it does not establish a separate explicit license for the ONNX model weights.
- The model is derived from the LibriTTS-R dataset and fine-tuned from another English lessac model. Downstream reuse terms and attribution duties need to be confirmed from the upstream model release and official license records.
- Dataset attribution, public redistribution, commercial use, and model redistribution can require different checks and notices.
- The license of generated speech is not automatically clear. Attribution and any source voice restrictions do not make the voices commercially safe.
- Speaker selection does not identify an individual as the owner or performer of the output. This is not a claim that the selected speakers or derived effects are licensed for commercial use.
- The external `spoken-players-voicepack` engine is GPL-3.0-or-later and includes third-party GPL, Apache, MIT, BSD, and other components. Its license obligations must be reviewed before distributing its source or binaries.

No commercial safety or permission claim is made by this project.
