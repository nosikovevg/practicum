print("1. Программа запущена", flush=True)
import queue
import sounddevice as sd
import vosk 
import json
import words
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from skills import *
print("2. Модули импортированы", flush=True)

#python -m sounddevice (выполнить команду в терминале, для определения микрофона)
device = sd.default.device
samplerate = int(sd.query_devices(device[0], 'input')['default_samplerate'])
q = queue.Queue()

print("3. Загружаю модель Vosk", flush=True)
model = vosk.Model('vosk-model-ru-0.10')
print("4. Модель Vosk загружена", flush=True)

def callback(indata, frames, time, status):
    q.put(bytes(indata))

def recognize(data, vectorizer, clf):
    trg =words.TRIGGERS.intersection(data.split())
    if not trg:
          return
    data.replace(list(trg)[0], '')
    text_vector = vectorizer.transform([data]).toarray()[0]
    answer = clf.predict([text_vector])[0]

    func_name = answer.split()[0]
    speaker(answer.replace(func_name, ''))
    exec(func_name + '()')
 



def main():
    vectorizer = CountVectorizer()
    vectors = vectorizer.fit_transform(list(words.data_set.keys()))

    clf = LogisticRegression()
    clf.fit(vectors, list(words.data_set.values()))

    del words.data_set

    with sd.RawInputStream(samplerate=samplerate, blocksize = 48000, device=device,
                dtype="int16", channels=1, callback=callback):
        rec = vosk.KaldiRecognizer(model, samplerate)
        print("5. Микрофон открыт. Скажите: крендель привет", flush=True)
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                    data = json.loads(rec.Result())['text']
                    print("Распознано:", repr(data), flush=True)
                    recognize(data, vectorizer, clf)
            # else:
            #         print(rec.PartialResult())
           
if __name__ == '__main__':
     main()
