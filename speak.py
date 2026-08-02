import asyncio
import edge_tts
import pygame
import os
import time

VOICE = "en-US-ChristopherNeural"

pygame.mixer.init()


async def _speak(text):

    filename = "voice.mp3"

    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate="-10%",
        pitch="-8Hz"
    )

    await communicate.save(filename)

    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.music.unload()

    if os.path.exists(filename):
        os.remove(filename)


def speak(text):
    print("Jarvis:", text)
    asyncio.run(_speak(text))