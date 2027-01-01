# Hailuo TTS API Wrapper

[English](README.md) | **Русский**

[![PyPI](https://img.shields.io/pypi/v/hailuo-tts-api)](https://pypi.org/project/hailuo-tts-api/)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![HF Demo](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Demo-orange)](https://huggingface.co/spaces/daswer123/Hailio-TTS-API)
[![License](https://img.shields.io/badge/license-MIT-green)](#лицензия)

Лёгкая Python-обёртка и Gradio-демо для **MiniMax / Hailuo T2A v2 API** — выразительные голоса, эмоции, настройка скорости и высоты, паузы (`<#1.5#>`) и клонирование голоса в несколько строчек кода.

| | |
|---|---|
| **Минимум зависимостей** — только `requests` (Gradio опционально для `app.py`) | **Модели** — `hd` (`speech-01-hd`), `turbo` (`speech-01-turbo`), а также `hd-02` / `turbo-02` |
| **Тонкая настройка голоса** — скорость (`0.5–2.0`), громкость (`0–10`), тон (`-12..12`), эмоции, выбор языка | **Клонирование голоса** — загрузка MP3/M4A/WAV, предпрослушка и повторное использование `voice_id` |

> Нужны API Key и Group ID из личного кабинета MiniMax: [intl.minimaxi.com](https://intl.minimaxi.com/user-center/basic-information/interface-key). При необходимости адрес эндпоинта можно переопределить через `api_url=...` в `HailuoTTS.create(...)`.

---

## Установка

```bash
pip install hailuo-tts-api
```

Для локального веб-интерфейса (`app.py`):

```bash
pip install gradio
```

---

## Быстрый старт

### Синтез речи

```python
from hailuo_tts import HailuoTTS

tts = HailuoTTS.create(
    api_key="your_api_key",
    group_id="your_group_id",
    model="turbo",  # "hd", "turbo", "hd-02", "turbo-02"
)

tts.set_voice("Calm_Woman")
tts.set_voice_params(speed=1.1, volume=1.0, pitch=0)
tts.set_emotion("happy")  # поддерживается в speech-01-turbo
tts.set_language_boost("auto")

tts.text_to_speech(
    text="Привет!<#0.8#> Это Hailuo TTS.",
    output_path="hello",  # сохранит hello.mp3
    format="mp3",
)
```

### Клонирование голоса

> **Важно:** MiniMax списывает оплату за подтверждённый клон при первом использовании в синтезе; неиспользованные клоны хранятся 7 дней (168 часов).

```python
file_id = tts.upload_voice_file("sample.mp3")  # mp3 / m4a / wav, до 20 МБ
response, demo_path = tts.clone_voice(
    file_id=file_id,
    voice_id="MyVoice123",  # от 8 символов, начинается с буквы, содержит цифры
    output_path="demo_voice",
    preview_text="Тест клонированного голоса.",
)

tts.set_voice("MyVoice123")
tts.text_to_speech("Озвучка клонированным голосом.", output_path="cloned")
```

### Веб-интерфейс Gradio

```bash
python app.py
```

---

## Настройки аудио и голосов

- **Форматы:** `mp3`, `pcm`, `flac` · **Частота:** `8000`, `16000`, `22050`, `24000`, `32000` Гц · **Битрейт:** `32000`, `64000`, `128000` бит/с · **Каналы:** `1` (моно), `2` (стерео)
- **Эмоции (`turbo`):** `happy`, `sad`, `angry`, `fearful`, `disgusted`, `surprised`, `neutral`
- **Встроенные голоса:** `Friendly_Person`, `Wise_Woman`, `Calm_Woman`, `Deep_Voice_Man`, `Casual_Guy`, `Lively_Girl`, `Patient_Man`, `Young_Knight`, `Determined_Man`, `Lovely_Girl`, `Decent_Boy`, `Imposing_Manner`, `Elegant_Man`, `Abbess`, `Sweet_Girl_2`, `Exuberant_Girl`, `Inspirational_girl`

---

## Лицензия

MIT License.
