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
#####################################################
def recognize(data, vectorizer, clf):
    tokens = data.lower().split()

    if not words.TRIGGERS.intersection(tokens):
        return

    command = " ".join(
        token for token in tokens
        if token not in words.TRIGGERS
    )

    print("Команда без обращения:", repr(command), flush=True)

    if not command:
        return

    text_vector = vectorizer.transform([command])
    answer = clf.predict(text_vector)[0]

    print("Ответ классификатора:", repr(answer), flush=True)

    func_name, _, reply = answer.partition(" ")

    actions = {
        "weather": weather,
        "browser": browser,
        "game": game,
        "offpc": offpc,
        "offBot": offBot,
        "passive": passive,
    }

    action = actions.get(func_name)

    if action is None:
        print("Неизвестная функция:", func_name, flush=True)
        return

    if reply:
        print("Начинаю озвучивание:", repr(reply), flush=True)
        speaker(reply)
        print("Озвучивание завершено", flush=True)

    print("Вызываю функцию:", func_name, flush=True)
    action()
    print("Функция завершена:", func_name, flush=True)
 
#####################################################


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
