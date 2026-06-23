import asyncio
import edge_tts
import pygame
import time
import os
import speech_recognition as sr

pygame.mixer.init()

async def speak(text):
    filename = "voice.mp3"

    await edge_tts.Communicate(
        text=text,
        voice="en-US-AriaNeural"
    ).save(filename)

    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.music.unload()

    os.remove(filename)


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except Exception as e:
            print("Listen Error:", e)
            return ""

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except Exception as e:
        print("Recognition Error:", e)
        return ""