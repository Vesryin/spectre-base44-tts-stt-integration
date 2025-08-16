from fastapi import FastAPI, UploadFile, File, WebSocket
from fastapi.responses import FileResponse
from audio_integration.tts import text_to_speech
from audio_integration.tts_stream import router as tts_stream_router
from audio_integration.stt import speech_to_text
from audio_integration.stt_stream import stt_stream_endpoint

app = FastAPI()
app.include_router(tts_stream_router)

@app.post("/tts/")
async def tts_endpoint(text: str):
    file_path = text_to_speech(text)
    return FileResponse(file_path, media_type="audio/wav")

@app.post("/stt/")
async def stt_endpoint(file: UploadFile = File(...)):
    temp_file = f"logs/{file.filename}"
    with open(temp_file, "wb") as f:
        f.write(await file.read())
    transcription = speech_to_text(temp_file)
    return {"text": transcription}

@app.websocket("/stt_stream/")
async def stt_stream(websocket: WebSocket):
    await stt_stream_endpoint(websocket)
