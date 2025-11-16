import asyncio
import edge_tts
import os

print("Welcome to RoboSpeaker 1.1 (Edge TTS Edition)")

async def speak(text):
    voice = "en-US-AriaNeural"
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save("speech.mp3")
    os.system("start speech.mp3")

while True:
    x = input("Enter what you want me to speak (or 'q' to quit): ")
    if x.lower() == 'q':
        print("Goodbye!")
        break
    asyncio.run(speak(x))
