# voice-cloning
This project is designed to explore and investigate voice generation.

## Pre-requisites for software installation (windows)
#### * You have downloaded and installed Visual C++ redistributable for desktop development tools.
#### * Download ffmpeg and add the address of the "bin" folder, which is inside the ffmpeg download, to the user's environment variables, inside Path.

#### * install virtualenv for python.
#### * Create and activate the python virtual environment
#### * install the requirements.txt <pip install -r requirements.txt> -> check the installation of pytorch and torchaudio, since if you don't have a GPU you must install the CPU version of pytorch compatible with the same version

## Main files

### clone.py -> This file is configured with the reference audio.wav of the voice we want to clone, a prompt is added that we want to be reproduced in the output audio.

### conversor_opus_wav.py -> This file helps us to convert audio of people's voices (Like our voice) from applications like whatsapp or telegram to .wav files

## Usage
#### Once everything is installed, all that remains is to create the reference .wav file, then modify the prompt of clone.py and execute clone.py and we will have our output audio.