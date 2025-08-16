from fastapi import WebSocket
from faster_whisper import WhisperModel
import io

model = WhisperModel("large-v2", device="cuda", compute_type="float16")

async def stt_stream_endpoint(websocket: WebSocket):
    await websocket.accept()
    buffer = io.BytesIO()

    while True:
        try:
            data = await websocket.receive_bytes()
            if not data:
                break
            buffer.write(data)
            buffer.seek(0)
            segments, _ = model.transcribe(buffer)
            partial_text = " ".join([s.text for s in segments])
            await websocket.send_json({"partial_text": partial_text})
            buffer.seek(0, io.SEEK_END)
        except Exception as e:
            await websocket.send_json({"error": str(e)})
