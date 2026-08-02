from voice import listen
from speak import speak
from commands import execute

speak("Jarvis activated.")

while True:
    command = listen()

    if not command:
        continue

    if command == "exit":
        speak("Goodbye")
        break

    execute(command)