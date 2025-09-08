# VTT to Voice

This script converts a VTT (Web Video Text Tracks) subtitle file to an audio file using Google Text-to-Speech (gTTS). 

** Cantonese is not supported **

## Features

- Converts VTT captions to speech.
- Preserves the timing and pauses from the VTT file.
- Supports multiple languages.
- Allows adjusting the playback speed.

## Installation

This project uses `uv` for package management. To install the dependencies, run:

```bash
uv pip install -r requirements.txt
```

## Usage

```bash
python main_gtts.py <input_vtt> <output_audio> [--lang <language_code>] [--playback_speed <speed>]
```

### Arguments

- `input_vtt`: The path to the input VTT file.
- `output_audio`: The path to the output audio file.
- `--lang`: The language for the text-to-speech conversion (default: `en`).
- `--playback_speed`: The playback speed of the audio (default: `1.2`). It is recommended to keep this value between 1.2 and 1.3 for optimal results.

### Example

```bash
python main_gtts.py subtitle-en.vtt output.mp3 --lang en --playback_speed 1.25
```

## Supported Languages

Here is a list of the supported languages and their corresponding language codes:

- `af`: Afrikaans
- `ar`: Arabic
- `bg`: Bulgarian
- `bn`: Bengali
- `bs`: Bosnian
- `ca`: Catalan
- `cs`: Czech
- `cy`: Welsh
- `da`: Danish
- `de`: German
- `el`: Greek
- `en`: English
- `eo`: Esperanto
- `es`: Spanish
- `et`: Estonian
- `fi`: Finnish
- `fr`: French
- `gu`: Gujarati
- `hi`: Hindi
- `hr`: Croatian
- `hu`: Hungarian
- `hy`: Armenian
- `id`: Indonesian
- `is`: Icelandic
- `it`: Italian
- `iw`: Hebrew
- `ja`: Japanese
- `jw`: Javanese
- `km`: Khmer
- `kn`: Kannada
- `ko`: Korean
- `la`: Latin
- `lv`: Latvian
- `mk`: Macedonian
- `ml`: Malayalam
- `mr`: Marathi
- `ms`: Malay
- `my`: Myanmar (Burmese)
- `ne`: Nepali
- `nl`: Dutch
- `no`: Norwegian
- `pl`: Polish
- `pt`: Portuguese
- `ro`: Romanian
- `ru`: Russian
- `si`: Sinhala
- `sk`: Slovak
- `sq`: Albanian
- `sr`: Serbian
- `su`: Sundanese
- `sv`: Swedish
- `sw`: Swahili
- `ta`: Tamil
- `te`: Telugu
- `th`: Thai
- `tl`: Filipino
- `tr`: Turkish
- `uk`: Ukrainian
- `ur`: Urdu
- `vi`: Vietnamese
- `zh-CN`: Chinese
- `zh-TW`: Chinese (Mandarin/Taiwan)
- `zh`: Chinese (Mandarin)