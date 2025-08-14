import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import datetime

engine = pyttsx3.init()
voices = engine.getProperty('voices')       # getting details of current voice
engine.setProperty('voice', voices[1].id) 
engine.setProperty('rate', 200)          # setting up new voice rate 

def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def command():
    content= " "
    while content == " " :
# obtain audio from the microphone
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Say something!")
            audio = r.listen(source)

        try:
            content = r.recognize_google(audio, language='en-IN')
            print("You said......" + content)
        except Exception as e:
            print("Please try again...")

    return content

def main_process():
    while True:
        request= command().lower()
        if "hello" in request:
            speak("Hello, how can I help you?")
        elif "play music" in request:
            speak("Playing music for you.")
            speak("Playing music")
            song = random.randint(1, 3)
            if song == 1:
                webbrowser.open("https://www.youtube.com/watch?v=BSJa1UytM8w")
            elif song == 2:
                 webbrowser.open("https://www.youtube.com/watch?v=cUmUOb7j3dc")
            elif "say time" in request:
                now_time = datetime.datetime.now().now.strftime("%H:%M")
                speak(" current time is" + str(now_time))
    
main_process()

