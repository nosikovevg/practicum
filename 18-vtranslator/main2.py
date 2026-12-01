import os
import re
from moviepy import VideoFileClip, AudioFileClip
from gtts import gTTS
import speech_recognition as sr
#from googletrans import Translator
from deep_translator import GoogleTranslator
import yt_dlp


def video_downloader(video_url):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': '%(title)s.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url, download=True)
        file_name = ydl.prepare_filename(info)
        file_name = os.path.splitext(file_name)[0] + ".mp4"
    print(file_name, "скачан!")
    return file_name


# def translate_text(text, chunk_size=4000):
#     translator = Translator()
#     parts = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
#     result = []
#     for part in parts:
#         # googletrans 3.1.0a0 — синхронный. Если у вас 4.x: используйте async/await
#         result.append(translator.translate(part, dest="ru", src="en").text)
#     print("Текст переведен.")
#     return " ".join(result)
################################################################
def translate_text(text, chunk_size=4500):
    translator = GoogleTranslator(source="en", target="ru")
    parts = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
    result = []
    for i, part in enumerate(parts, 1):
        result.append(translator.translate(part))
        print(f"  Переведено {i} / {len(parts)}")
    print("Текст переведен.")
    return " ".join(result)



################################################################

# def transcribe_audio(audio_path):
#     r = sr.Recognizer()
#     with sr.AudioFile(audio_path) as source:
#         audio = r.record(source)
#     return r.recognize_sphinx(audio, language="en-US")
#################################################################
from faster_whisper import WhisperModel

_model = None

def transcribe_audio(audio_path):
    global _model
    if _model is None:
        # "base" быстрее, "small" точнее; при первом запуске модель скачается
        _model = WhisperModel("small", device="cpu", compute_type="int8")
    segments, _ = _model.transcribe(audio_path, language="en")
    return " ".join(segment.text.strip() for segment in segments)

#################################################################
def translate_video(file_name):
    base, _ = os.path.splitext(file_name)
    output_filename = re.sub(r'[<>:"/\\|?*]', "_", base) + "_ru.mp4"

    video = VideoFileClip(file_name)
    video.audio.write_audiofile("temp_audio.wav")

    text = transcribe_audio("temp_audio.wav")
    translated_text = translate_text(text)

    gTTS(text=translated_text, lang="ru").save("translated_audio.mp3")
    new_audio = AudioFileClip("translated_audio.mp3")

    # обрезаем озвучку по длине видео, если она длиннее
    if new_audio.duration > video.duration:
        new_audio = new_audio.subclipped(0, video.duration)

    final_video = video.with_audio(new_audio)
    final_video.write_videofile(output_filename)

    video.close()
    new_audio.close()
    for f in ("temp_audio.wav", "translated_audio.mp3"):
        os.remove(f)
    print(f"Видео с переводом '{output_filename}' создано.")


if __name__ == '__main__':
    url = input('введите ссылку на видео: ')
    filename = video_downloader(url)
    translate_video(filename)