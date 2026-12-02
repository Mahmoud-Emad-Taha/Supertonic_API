# Supertonic 3 TTS API

A small FastAPI server that turns text into speech with Supertonic 3, running
on CPU. No GPU and no API key.

It has exactly two endpoints:

| Method | Path | Purpose |
|---|---|---|
| `POST` | `/generate` | Generate speech and store it as a WAV |
| `GET` | `/audio/{audio_id}` | Return the stored WAV |

## Requirements

- Python 3.10+ (tested with 3.12)
- ~400 MB free disk for the model
- CPU only

## Install and run

```bash
git clone https://github.com/YOUR_USERNAME/supertonic-tts-api.git
cd supertonic-api

python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python main.py
```

Or simply:

```bash
./run.sh
PORT=8025 ./run.sh
```

The server runs on `http://0.0.0.0:8025` by default.

On the first run the model (~386 MB) is downloaded automatically to
`~/.cache/supertonic3`. Later runs load it from there in a few seconds. The
model is not part of this repository.

## API

### `POST /generate`

```bash
curl -X POST http://127.0.0.1:8021/generate \
  -H "Content-Type: application/json" \
  -d '{"text":"مرحبا بك","voice_type":"F2","lang":"ar"}'
```

```json
{
  "id": "4a51be56fafc42fcb8613fd5f9104f7d",
  "audio_url": "/audio/4a51be56fafc42fcb8613fd5f9104f7d"
}
```

| Field | Default | Notes |
|---|---|---|
| `text` | required | Text to speak |
| `voice_type` | `F2` | `F1`–`F5` female, `M1`–`M5` male |
| `lang` | `ar` | Any Supertonic language code, e.g. `en`, `fr`, `tr` |
| `total_steps` | `8` | Higher = better quality, slower |
| `speed` | `1.0` | `0.7` slow to `2.0` fast |

### `GET /audio/{audio_id}`

```bash
curl -OJ http://127.0.0.1:8021/audio/4a51be56fafc42fcb8613fd5f9104f7d
```

Generated files are saved in `audio_store/` next to `final_api.py`. Delete old
files with `rm audio_store/*.wav`.

## Files

```text
main.py       the server
requirements.txt   dependencies
run.sh             creates the venv, installs and starts the server
```
