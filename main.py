import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Listening... (stop deyish orqali tugating)")

    while True:
        try:
            audio = r.listen(source)

            text = r.recognize_google(audio, language="en-US").lower()

            print("You:", text)

            if text == "stop":
                print("Dastur to'xtadi.")
                break

            with open("words.txt", "a", encoding="utf-8") as f:
                f.write(text + "\n")

        except sr.UnknownValueError:
            print("Tushunmadim...")
        except Exception as e:
            print(e)