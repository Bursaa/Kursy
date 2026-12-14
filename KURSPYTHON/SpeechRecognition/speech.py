import speech_recognition as sr
r = sr.Recognizer()

with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source)
    print("Speak now!!")
    audio = r.listen(source)

    try:
        text = r.recognize_google(audio, None, "pl")
        print("You said: {}".format(text))
    except:
        print("Sorry couldn't recognize your voice")

