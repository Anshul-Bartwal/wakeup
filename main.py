from vosk import Model,KaldiRecognizer
import sounddevice as sd
import json
import queue
phrase="hello"
counter=0
q=queue.Queue()
#change the path to the model in your system
model=Model("model/vosk-model-small-en-us-0.15/vosk-model-small-en-us-0.15")
recognizer=KaldiRecognizer(model,16000)
def callback(indata, frames, time, status):
    q.put(bytes(indata))
    
with sd.RawInputStream(
        samplerate=16000,
        dtype="int16",
        blocksize=8000,
        channels=1,
        callback=callback):
    print("Listening...")

    while True:
        data=q.get()
        if recognizer.AcceptWaveform(data):
            result=json.loads(recognizer.Result())
            text=(result.get("text","")).lower()
            print(text)
            if (phrase in text):
                counter+=1
                print(counter)
                


    



