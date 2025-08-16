from TTS.api import TTS

tts_model = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=False, gpu=True)

def text_to_speech(text: str, output_file: str = "logs/output.wav"):
    tts_model.tts_to_file(text=text, file_path=output_file)
    return output_file
