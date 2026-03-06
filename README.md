# model
- download the model from [here](https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip) and extract it and change the path in code
# why
- imported sounddevice as sd to get audio steam

## first make a venv
```bash
python -m venv venv
```
## then install dependecies
- vosk : for speech to text engine
```bash
pip install vosk
```
- sounddevice: for taking input frommic

## imports
```py
from vosk import Model,KaldiRecognizer
```
- KaldiRecognizer: to import the recognizing engine
```py
import sounddevice as sd
```
- sounddevice: for taking raw audio input directly from mic
```py
import json
```
- json: as vosk gives output in json format but as a string now to convert the string to a python dictionary type structure
```py
import queue
```
- queue: to have a seperate audio thread where audio chunks are stored in a aueue for correct logical access andd if we have no audio input the queue waits instead of looping around

## Loading model and recognizer
```py
model=Model("vosk model")
recognizer=KaldiRecognizer(model,samplerate)
```
- here samplerate must be same as the sample rate of input
## starting audio input
```py

with sd.rawInputStream(
        samplerate=16000, #sample rate remember???
        dtype='int16',#dtype remember???
        channels=1,#mono audio cuz why we need stereo in this as stereo will just increase the inputandno help
        callback=callback #a callback func which puts the audio chunks in queue
)
```
- callback func
```py 
def callback(indata, frames, time, status):
    q.put(bytes(indata))
```
## getting data and processing it
- starting inpput stream
- getting  data outof queue 
- checking if our model accept wave form
- now load the recognizer result into json format / python dictionary 
```py
with sd.RawInputStream(
        samplerate=16000,
        dtype="int16",
        blocksize=8000,
        channels=1,
        callback=callback):
    print("Listening...")

    # opening the audio stream ^
    while True:
        data=q.get() # taking the data out of queue
        if(recognizer.AcceptWaveform(data)): # checking if model accepts wave form
            result=json.loads(recognizer.Result())

```