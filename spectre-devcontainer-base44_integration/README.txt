# Spectra Audio Integration DevContainer

This devcontainer provides a fully backend, GPU-ready TTS and STT system for Spectra, ready to plug into Base44. Streaming endpoints are included for real-time audio processing.

## Folder Structure
spectra-devcontainer/
├─ .devcontainer/
│ ├─ devcontainer.json
│ └─ Dockerfile
├─ audio_integration/
│ ├─ init.py
│ ├─ tts.py
│ ├─ tts_stream.py
│ ├─ stt.py
│ └─ stt_stream.py
├─ app.py
├─ requirements.txt
└─ logs/

less
Copy
Edit

## Setup

1. Open this folder in VS Code.
2. Build the devcontainer when prompted.
3. Start the backend:
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
Endpoints
Text-to-Speech (TTS)
Full TTS: POST /tts/

Body: JSON { "text": "Hello Spectra!" }

Returns: WAV audio file

Streaming TTS: POST /tts_stream/

Body: JSON { "text": "Hello Spectra!" }

Returns: streaming WAV chunks for real-time playback

Speech-to-Text (STT)
Full STT: POST /stt/

Body: multipart/form-data with file field (MP3/WAV/FLAC)

Returns: JSON { "text": "Transcribed text" }

Streaming STT: WebSocket /stt_stream/

Send: audio bytes in chunks

Receive: partial JSON { "partial_text": "transcribed so far" }

Notes
Fully GPU-accelerated (requires CUDA-compatible GPU).

Backend-only — no frontend required.

Compatible with Base44 integration to earn free credits.

Logs and temporary files stored in logs/.

Chunked streaming is implemented for faster TTS/STT interaction.

Quick Usage Example (TTS)
bash
Copy
Edit
curl -X POST "http://localhost:8000/tts/" -H "Content-Type: application/json" -d '{"text":"Hello Spectra!"}' --output output.wav
Quick Usage Example (STT)
bash
Copy
Edit
curl -X POST "http://localhost:8000/stt/" -F "file=@audio_sample.wav"

This README will make your ZIP fully self-explanatory — anyone (or Base44) can start calling TTS/STT endpoints immediately.  