import asyncio
import webbrowser
from speech import speak, listen
from datetime import datetime
from weather import get_weather
from reminders import add_reminder, get_reminders
from news import get_news

asyncio.run(speak("Hello, how can I help you?"))

while True:

    command = listen()

    if not command:
        continue

    if "hello" in command:
        asyncio.run(speak("Hello Priyanshu"))

    elif "how" in command:
        asyncio.run(speak("I am doing great"))

    elif "exit" in command:
        asyncio.run(speak("Aadios"))
        break
    
    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        asyncio.run(speak(f"The time is {current_time}"))
    
    elif "open google" in command:
        asyncio.run(speak("Opening Google"))
        webbrowser.open("https://www.google.com")
    
    elif "open youtube" in command:
        asyncio.run(speak("Opening YouTube"))
        webbrowser.open("https://www.youtube.com")
    
    elif "weather" in command:

        result = get_weather("Brahmapur")

        if result:

            temp, desc = result

            asyncio.run(
                speak(
                    f"The temperature is {temp:.1f} degrees Celsius with {desc}"
                )
            )

        else:
            asyncio.run(
                speak(
                    "Sorry, I could not get the weather."
                )
            )
    elif "news" in command:

        headlines = get_news()

        asyncio.run(
            speak("Here are the top headlines")
        )

        for headline in headlines:
            asyncio.run(
                speak(headline)
            )