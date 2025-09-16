from typing import Union
from playsound3 import playsound
import edge_tts
from edge_tts import VoicesManager
from pydantic import BaseModel

from fastapi import FastAPI

app = FastAPI()

class TTSRequest(BaseModel):
    text: str
    voice: str | None = "id-ID-ArdiNeural"
    gender: str | None = "Male"

@app.post("/")
async def text_to_speech(request: TTSRequest):
    try:
        text = request.text
        voice = request.voice
        gender = request.gender
        output_file = "output.mp3"

        if gender == "Male":
            voice = "id-ID-ArdiNeural"
        else:
            voice = "id-ID-GadisNeural"

        communicate = edge_tts.Communicate(text, voice, rate="-20%", pitch="+5Hz")
        await communicate.save(output_file)
        playsound(output_file, block=False)
        return {"status": "success", "message": "Suara berhasil dihasilkan"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
