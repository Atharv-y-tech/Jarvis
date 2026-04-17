import speech_recognition as sr

r = sr.Recognizer()
with sr.Microphone() as source:
    print("Say something")
    audio = r.listen(source, timeout=2)

print(r.recognize_google(audio))
