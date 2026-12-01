import os, webbrowser, sys, requests, subprocess, pyttsx3

#Инициализация голосового "движка" при старте программы
engine = pyttsx3.init()
engine.setProperty('rate', 180)

def speaker(text):
    '''Озвучка текста'''
    engine.say(text)
    engine.runAndWait()
    



def browser():
    webbrowser.open('https://www.youtube.com', new=2)
    # print('браузер запущен')

def game():
    subprocess.Popen('C:/Windows/System32/mspaint.exe')
    #print('игра запущена')

def offpc():
    #Эта команда отключает ПК под управлением Windows
    # os.system('shutdown/s')
    print('пк выключен')

def weather():
###########################################
    API_KEY = "06a38160cdae8f0f1f07ddd98a1fc1b3"
    city = "Novokuznetsk"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",  # температура в градусах Цельсия
        "lang": "ru",  # описание погоды на русском языке
    }
    response = requests.get(
        "https://openweathermap.org", params=params
    )
    w = response.json()
###########################################
    #print(w)    
    #print('weather')
    speaker(f"На улице {w['weather'][0]['description']}")


def offBot():
    sys.exit()


def passive():
    pass
