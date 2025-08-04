from TTS.api import TTS

# Elegí el modelo YourTTS desde Hugging Face
tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2")

# Texto que querés que diga tu voz
texto = "Hola este es el texto que utilizaremos para generar el nuevo audio"

# Audio de referencia (tu voz)
wav_referencia = "voz_de_referencia.wav"

# Generá el audio y guardalo como salida.wav
tts.tts_to_file(
    text=texto,
    speaker_wav=wav_referencia,
    language="es",
    file_path="salida.wav"
)
