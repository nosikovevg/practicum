from moviepy import VideoFileClip, AudioFileClip
from gtts import gTTS
import speech_recognition as sr
from googletrans import Translator
import yt_dlp
import os


def video_downloader(video_url):
        
    ydl_opts = {'format': 'bestvideo+bestaudio/best',
            'outtmpl': '%(title)s.%(ext)s'}                
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=True)
            file_name = f'{info["title"]}.{info["ext"]}'
    
    print(file_name, "скачан!")
    return file_name


def translate_text(text_to_translate, file=True):
    if file:
         with open(text_to_translate, "r", encoding="utf-8") as f:
              text = f.read()
    else:
         text = text_to_translate
    translator = Translator()
    translated_text = translator.translate(text, dest="ru", src="en").text
    print(f"Текст переведен.")
    return translated_text


def transcribe_audio(audio_path):
    r = sr.Recognizer()
    with sr.AudioFile(audio_path) as source:
         audio = r.record(source)
    transcription = r.recognize_sphinx(audio, language="en-US")
    with open("transcription.txt", "w", encoding="utf-8") as f:
         f.write(transcription)
    print(f"Транскрипция сохранена в файл 'transcription.txt'.")
    return "transcription.txt"


def translate_video(file_name):
    output_filename = translate_text(file_name, file =False)
    video = VideoFileClip(file_name)
    audio = video.audio
    temp_audio_file = "temp_audio.wav"
    audio.write_audiofile(temp_audio_file)
    audio_text = transcribe_audio(temp_audio_file)
    translated_text = translate_text(audio_text)
    tts = gTTS(text=translated_text, lang="ru")
    tts.save("translated_audio.mp3")
    new_audio = AudioFileClip("translated_audio.mp3")
    final_video = video.set_audio(new_audio)
    final_video.write_videofile(output_filename)

    os.remove("temp_audio.wav")
    os.remove("translated_audio.mp3")
    os.remove("transcription.txt")
    print(f"Видео с переводом '{output_filename}' создано.")
if __name__== '__main__':
    url = input('введите ссылку на видео: ')

    filename =video_downloader(url)

