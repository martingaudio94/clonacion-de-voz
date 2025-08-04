# clonacion-de-voz
Este proyecto  esta diseñado para explorar e investigar la generacion de voz.

## Pre-requisitos para la instalacion del software (windows)
#### * Tenes descargado e instalado tools de - Visual C++ redistribuible para desarrollo desktop.
#### * Descargar ffmpeg y agregar a las variables de entorno del usuario , dentro de Path la direccion de la carpeta "bin" que esta dentro de la descarga ffmpeg

#### * instalar virtualenv para python.
#### * Crear y activar el entorno virtual de python
#### * instalar los requirements.txt <pip install -r requirements.txt>  -> revisar la instalacion de pytorch y torchaudio , ya que si no se tiene GPU se debe instalar la version de pytorch CPU compatible con la misma version

## Archivos principales

### clone.py -> Este archivo se configura con el audio.wav de referencia de la voz que queremos clonar, se agrega un prompt que queremos que se reproduzca en el audio de salida.

### conversor_open_wav.py -> Este archivo nos sirve para convertir audio de voces de personas (Como nuestra voz) desde applicaciones como whatsapp o telegram a archivos .wav

## Uso 
#### Una vez instalado todo lo que nos queda es , crear el archivo.wav de referencia, luego modificar el prompt del clone.py y ejecutar el clone.py y tendremos nuestro audio de salida
