import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
import time

engine = pyttsx3.init()
engine.setProperty("rate", 175)

newsapi = "a9497fc13f4b4efc9527f056784cb36c"  # you already have a valid one

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def normalize_song_name(text):
    junk_words = ["song", "the", "please"]
    words = text.lower().split()
    cleaned = [w for w in words if w not in junk_words]
    return "".join(cleaned)

def get_news():
    speak("Fetching the latest news")

    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "country": "us",
        "apiKey": newsapi,
        "pageSize": 5
    }

    r = requests.get(url, params=params)

    if r.status_code != 200:
        speak("Failed to fetch news")
        return

    data = r.json()
    articles = data.get("articles", [])

    if not articles:
        speak("No news found")
        return

    for article in articles:
        title = article.get("title")
        if title:
            speak(title)
            time.sleep(0.5)

def processCommand(c):
    c = c.lower().strip()

    # 🔥 NEWS FIRST (VERY IMPORTANT)
    if "news" in c:
        get_news()
        return

    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open facebook" in c:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")

    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c:
        speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com")

    elif c.startswith("play"):
        raw_song = c.replace("play", "").strip()
        song = normalize_song_name(raw_song)

        found = False
        for key in musicLibrary.music:
            if song in key.lower():
                speak(f"Playing {key}")
                webbrowser.open(musicLibrary.music[key])
                found = True
                break

        if not found:
            speak("Sorry, I could not find that song")

    else:
        speak("I did not understand that")

if __name__ == "__main__":
    recognizer = sr.Recognizer()
    speak("Initializing Jarvis")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)

            command = recognizer.recognize_google(audio)
            print("Heard:", command)

            if "jarvis" in command.lower():
                speak("Yes, how can I help you")

                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = recognizer.listen(source, timeout=8, phrase_time_limit=5)

                command = recognizer.recognize_google(audio)
                print("Command:", command)
                processCommand(command)

        except sr.WaitTimeoutError:
            continue
        except Exception as e:
            print("Error:", e)
