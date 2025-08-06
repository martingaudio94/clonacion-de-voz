import ffmpeg
from dotenv import load_dotenv
import os

load_dotenv()

input_file = "voces/" + os.getenv("DOWNLOAD_AUDIO_NAME") + ".opus"    # Tu archivo de Descargado
output_file = os.getenv("WAV_OUTPUT_NAME") + ".wav"

ffmpeg.input(input_file).output(output_file).run()
