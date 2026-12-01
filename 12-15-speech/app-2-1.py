import queue
import sounddevice as sd
import vosk 
import json

#python -m sounddevice (выполнить команду в терминале, для определения микрофона)
device = sd.default.device
samplerate = int(sd.query_devices(device[0], 'input')['default_samplerate'])
q = queue.Queue()
model = vosk.Model('vosk-model-ru-0.10')

def callback(indata, frames, time, status):
    q.put(bytes(indata))

with sd.RawInputStream(samplerate=samplerate, blocksize = 48000, device=device,
            dtype="int16", channels=1, callback=callback):
    rec = vosk.KaldiRecognizer(model, samplerate)
    while True:
        data = q.get()
        if rec.AcceptWaveform(data):
                data = json.loads(rec.Result())['text']
                print(data)
        # else:
        #         print(rec.PartialResult())
           
