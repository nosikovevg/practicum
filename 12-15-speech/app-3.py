import os
import speech_recognition as sr
mic = sr.Microphone()
#mic = sr.Microphone(device_index=1)
#print(sp.Microphone.list_microphone_names())
#list_mic = sp.Microphone.list_microphone_names()
# https://github.com/Uberi/speech_recognition/blob/master/examples/microphone_recognition.py

# obtain audio from the microphone
r = sr.Recognizer()
with mic as source:
    print("Say something!")
    audio = r.listen(source)

#-------------------------------
# recognize speech using Google Speech Recognition
try:
    # for testing purposes, we're just using the default API key
    # to use another API key, use `r.recognize_google(audio, key="GOOGLE_SPEECH_RECOGNITION_API_KEY")`
    # instead of `r.recognize_google(audio)`
    a = r.recognize_google(audio, language="ru-RU")
    print("Google Speech Recognition thinks you said " + a)
except sr.UnknownValueError:
    print("Google Speech Recognition could not understand audio")
except sr.RequestError as e:
    print("Could not request results from Google Speech Recognition service; {0}".format(e))
#-------------------------------

