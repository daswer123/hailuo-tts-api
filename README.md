# Hailuo TTS API Wrapper

**English** | [Русский](README.ru.md)

[![PyPI](https://img.shields.io/pypi/v/hailuo-tts-api)](https://pypi.org/project/hailuo-tts-api/)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![HF Demo](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Demo-orange)](https://huggingface.co/spaces/daswer123/Hailio-TTS-API)
[![License](https://img.shields.io/badge/license-MIT-green)](#license)

Lightweight Python wrapper and Gradio demo for the **MiniMax / Hailuo T2A v2 API** — expressive voices, emotions, speed/pitch tuning, custom pauses (`<#1.5#>`), and instant voice cloning in a handful of lines.

| | |
|---|---|
| **Zero bloat** — only depends on `requests` (Gradio optional for `app.py`) | **Models** — `hd` (`speech-01-hd`), `turbo` (`speech-01-turbo`), plus `hd-02` / `turbo-02` |
| **Fine voice control** — speed (`0.5–2.0`), volume (`0–10`), pitch (`-12..12`), emotions, language boost | **Voice cloning** — upload MP3/M4A/WAV, get a preview, reuse your cloned `voice_id` |

> Requires a MiniMax API Key and Group ID from [intl.minimaxi.com](https://intl.minimaxi.com/user-center/basic-information/interface-key). You can also override the API endpoint via `api_url=...` in `HailuoTTS.create(...)`.

---

## Install

```bash
pip install hailuo-tts-api
```

For the local Gradio UI (`app.py`):

```bash
pip install gradio
```

---

## Quick Start

### Text to Speech

```python
from hailuo_tts import HailuoTTS

tts = HailuoTTS.create(
    api_key="your_api_key",
    group_id="your_group_id",
    model="turbo",  # "hd", "turbo", "hd-02", "turbo-02"
)

tts.set_voice("Calm_Woman")
tts.set_voice_params(speed=1.1, volume=1.0, pitch=0)
tts.set_emotion("happy")  # supported on speech-01-turbo
tts.set_language_boost("auto")

tts.text_to_speech(
    text="Hello!<#0.8#> This is Hailuo TTS.",
    output_path="hello",  # saves hello.mp3
    format="mp3",
)
```

### Voice Cloning

> **Note:** MiniMax charges per confirmed cloned voice once used in synthesis; unused clones expire after 7 days (168h).

```python
file_id = tts.upload_voice_file("sample.mp3")  # mp3 / m4a / wav, <20MB
response, demo_path = tts.clone_voice(
    file_id=file_id,
    voice_id="MyVoice123",  # >=8 chars, starts with letter, includes digits
    output_path="demo_voice",
    preview_text="Testing my cloned voice.",
)

tts.set_voice("MyVoice123")
tts.text_to_speech("Now speaking with the cloned voice.", output_path="cloned")
```

### Gradio Web UI

```bash
python app.py
```

---

## Available Audio & Voice Settings

- **Formats:** `mp3`, `pcm`, `flac` · **Sample rates:** `8000`, `16000`, `22050`, `24000`, `32000` Hz · **Bitrates:** `32000`, `64000`, `128000` bps · **Channels:** `1` (mono), `2` (stereo)
- **Emotions (`turbo`):** `happy`, `sad`, `angry`, `fearful`, `disgusted`, `surprised`, `neutral`
- **Built-in voices:** `Friendly_Person`, `Wise_Woman`, `Calm_Woman`, `Deep_Voice_Man`, `Casual_Guy`, `Lively_Girl`, `Patient_Man`, `Young_Knight`, `Determined_Man`, `Lovely_Girl`, `Decent_Boy`, `Imposing_Manner`, `Elegant_Man`, `Abbess`, `Sweet_Girl_2`, `Exuberant_Girl`, `Inspirational_girl`

---

## License

MIT License.
