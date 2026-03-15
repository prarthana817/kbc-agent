import speech_recognition as sr
import webbrowser

recognizer = sr.Recognizer()

shop_name = "Sharma Kirana Store"
gift_options = ["Mixer Grinder", "Pressure Cooker", "Dinner Set"]

def listen():
    while True:
        with sr.Microphone() as source:
            print("Bolun...")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

        try:
            languages = ['en-IN', 'hi-IN', 'bn-IN']
            for lang in languages:
                try:
                    text = recognizer.recognize_google(audio, language=lang)
                    print("User:", text)
                    return text.lower()
                except sr.UnknownValueError:
                    continue
            # If all languages fail
            print("Voice bujhte parini, kripya fir se boliye.")
            continue  # Retry
        except sr.RequestError:
            print("Internet connection required for speech recognition.")
            return ""
        except sr.WaitTimeoutError:
            print("Timeout, kripya boliye.")
            continue

# Phase 1 Greeting
print("AI: Namaste! Main KBC Aashirvaad Utsav Contest support desk se bol rahi hoon.")
print(f"AI: Kya main {shop_name} se kisi se baat kar rahi hoon?")

reply = listen()
print("Debug: reply =", repr(reply))  # Debug print

if any(word in reply for word in ["yes", "haan", "haa", "hai", "han", "yes sir", "ji haan", "ji", "kar raha", "kar rahi", "hun", "hain", "hello", "namaste"]):

    print("AI: Kya aap shop ke owner hai?")
    reply = listen()

    if any(word in reply for word in ["yes", "haan", "haa", "hai", "han", "yes sir", "ji haan", "main", "owner", "ji", "hun", "hain", "kar raha", "kar rahi"]):

        # Phase 2 Congratulation
        print("AI: Bahut bahut badhai ho! Aapne KBC Aashirvaad Utsav Contest mein gift jeeta hai.")

        print("AI: Aapke paas 3 gift options hain.")
        print("Option 1:", gift_options[0])
        print("Option 2:", gift_options[1])
        print("Option 3:", gift_options[2])

        # Open the web page to show options
        webbrowser.open('index.html')

        print("AI: Kripya option number boliye.")
        gift = listen()

        print("AI: Theek hai ji. Aapne gift select kiya:", gift)

        # Phase 3 Address Capture
        print("AI: Ab gift dispatch ke liye mujhe aapka address chahiye.")

        print("AI: Shop number batayein.")
        shop_no = listen()

        print("AI: Market ya area ka naam batayein.")
        area = listen()

        print("AI: Nearest landmark batayein.")
        landmark = listen()

        print("AI: Ab apna 6 digit pincode dheere dheere boliye.")
        pincode = listen()

        print("AI: Aapka pincode hai:", pincode)

        print("AI: Dhanyavaad ji. Aapka gift jaldi dispatch ho jayega.")

    else:
        print("AI: Sorry ji. Data match nahi ho raha. Hum baad mein call karenge.")

else:
    print("AI: Hamare record ke hisaab se ye number", shop_name, "se linked hai.")