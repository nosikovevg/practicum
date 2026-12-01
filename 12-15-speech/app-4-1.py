import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty("voices")

# Ищем голос с поддержкой русского языка
for voice in voices:
  if (
      "ru" in voice.id.lower()
      or "russian" in voice.name.lower()
      or "irina" in voice.name.lower()
  ):
    engine.setProperty("voice", voice.id)
    break
else:
  print("Русский голос не найден. Доступные голоса:")
  for v in voices:
    print(f"- {v.name} ({v.id})")

engine.say("Привет! Теперь русский текст озвучивается правильно.")
engine.runAndWait()