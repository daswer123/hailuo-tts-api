import sys
import types
from unittest.mock import MagicMock

import pytest


def _ensure_stub_modules():
    if "urllib3" not in sys.modules:
        u3 = types.ModuleType("urllib3")
        u3.Retry = MagicMock()
        sys.modules["urllib3"] = u3
    if "requests" not in sys.modules:
        req = types.ModuleType("requests")
        req.post = MagicMock()
        req.Session = MagicMock()
        req.exceptions = types.SimpleNamespace(RequestException=Exception)
        adapters = types.ModuleType("requests.adapters")
        adapters.HTTPAdapter = MagicMock()
        sys.modules["requests"] = req
        sys.modules["requests.adapters"] = adapters


_ensure_stub_modules()

from hailuo_tts import HailuoTTS  # noqa: E402
from hailuo_tts import tts as tts_mod  # noqa: E402
from hailuo_tts import voice_clone as vc_mod  # noqa: E402


def test_create_and_model_switching():
    client = HailuoTTS.create(api_key="123-key-ok", group_id="grp1", model="turbo")
    assert client.model == "speech-01-turbo"
    client.set_emotion("happy")
    client.update_model("hd")
    assert client.model == "speech-01-hd"
    assert client.emotion is None


def test_create_rejects_empty_api_key():
    with pytest.raises(ValueError):
        HailuoTTS.create(api_key="   ", group_id="grp1")


def test_text_to_speech_does_not_mutate_voice_settings(monkeypatch, tmp_path):
    client = HailuoTTS.create(api_key="test_key", group_id="grp1", model="turbo")
    client.set_emotion("happy")

    payloads = []

    def fake_post(url, headers=None, json=None, timeout=None):
        payloads.append(json)
        resp = MagicMock()
        resp.status_code = 200
        resp.json.return_value = {"data": {"audio": b"ID3fake".hex()}}
        return resp

    monkeypatch.setattr(tts_mod.requests, "post", fake_post)

    out1 = tmp_path / "one"
    client.text_to_speech("Hello", output_path=str(out1))
    assert (tmp_path / "one.mp3").read_bytes() == b"ID3fake"
    assert payloads[0]["voice_setting"]["emotion"] == "happy"
    assert "emotion" not in client.voice_settings

    client.update_model("hd")
    out2 = tmp_path / "two"
    client.text_to_speech("World", output_path=str(out2))
    assert "emotion" not in payloads[1]["voice_setting"]


def test_text_to_speech_surfaces_base_resp_error(monkeypatch, tmp_path):
    client = HailuoTTS.create(api_key="test_key", group_id="grp1", model="hd")

    resp = MagicMock()
    resp.status_code = 200
    resp.json.return_value = {"base_resp": {"status_code": 1004, "status_msg": "invalid api key"}}
    monkeypatch.setattr(tts_mod.requests, "post", MagicMock(return_value=resp))

    with pytest.raises(Exception, match="invalid api key"):
        client.text_to_speech("Hello", output_path=str(tmp_path / "err"))


def test_upload_voice_file_and_validation(monkeypatch, tmp_path):
    client = HailuoTTS.create(api_key="test_key", group_id="grp1")
    sample = tmp_path / "voice.mp3"
    sample.write_bytes(b"fake mp3 bytes")

    resp = MagicMock()
    resp.status_code = 200
    resp.json.return_value = {"file": {"file_id": "file_42"}}
    monkeypatch.setattr(vc_mod.requests, "post", MagicMock(return_value=resp))

    assert client.upload_voice_file(str(sample)) == "file_42"

    bad_file = tmp_path / "voice.ogg"
    bad_file.write_bytes(b"ogg")
    with pytest.raises(ValueError):
        client.upload_voice_file(str(bad_file))
