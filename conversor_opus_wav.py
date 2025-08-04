import ffmpeg

input_file = "voces/audio_descargado.opus"    # Tu archivo de WhatsApp
output_file = "audio_convertido.wav"

ffmpeg.input(input_file).output(output_file).run()
