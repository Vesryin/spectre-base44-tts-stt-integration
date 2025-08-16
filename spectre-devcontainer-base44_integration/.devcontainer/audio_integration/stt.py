from faster_whisper import WhisperModel

model = WhisperModel("large-v2", device="cuda", compute_type="float16")

def speech_to_text(audio_path: str):
    segments, info = model.transcribe(audio_path)
    return " ".join([segment.text for segment in segments])
