
import os
import uuid
from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from supertonic import TTS

STORE_DIR = Path(__file__).resolve().parent / "audio_store"
STORE_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

tts = TTS(model=os.getenv("SUPERTONIC_MODEL", "supertonic-3"), auto_download=True)


class GenerateRequest(BaseModel):
    text: str
    voice_type: str = "F2"
    lang: str = "ar"
    total_steps: int = 8
    speed: float = 1.0


@app.post("/generate")
def generate(data: GenerateRequest):
    audio_id = uuid.uuid4().hex
    wav_path = STORE_DIR / f"{audio_id}.wav"

    try:
        style = tts.get_voice_style(voice_name=data.voice_type.upper())
        wav, _ = tts.synthesize(
            text=data.text,
            voice_style=style,
            lang=data.lang,
            total_steps=data.total_steps,
            speed=data.speed,
        )
        tts.save_audio(wav, str(wav_path))
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

    return {"id": audio_id, "audio_url": f"/audio/{audio_id}"}


@app.get("/audio/{audio_id}")
def get_audio(audio_id: str):
    if not audio_id.isalnum():
        raise HTTPException(status_code=400, detail="Invalid audio id")

    wav_path = STORE_DIR / f"{audio_id}.wav"
    if not wav_path.is_file():
        raise HTTPException(status_code=404, detail="Audio not found")

    return FileResponse(
        wav_path,
        media_type="audio/wav",
        filename=f"{audio_id}.wav",
    )


if __name__ == "__main__":
    uvicorn.run(
        app,
        host=os.getenv("FINAL_API_HOST", "0.0.0.0"),
        port=int(os.getenv("FINAL_API_PORT", "8025")),
        log_level="info",
    )
