from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from audio_integration.tts import tts_model
import io

app = FastAPI()

@app.post("/tts_stream/")
async def tts_stream(request: Request):
    data = await request.json()
    text = data.get("text", "")

    # Generator for streaming chunks
    def generate_chunks():
        # tts_model.stream_tts is pseudo-code for chunked output
        for chunk in tts_model.stream_tts(text):  
            yield chunk

    return StreamingResponse(generate_chunks(), media_type="audio/wav")
