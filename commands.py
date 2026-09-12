
import os
import json
import webbrowser
import urllib.parse
from abc import ABC, abstractmethod

from speak import speak
from ai import ask_ai
from weather import get_weather
from responses import thinking
from memory import remember, recall


class response(ABC):
    """Abstract response interface used by voice-command handlers."""

    @abstractmethod
    def speak(self):
        """Return a spoken version of the response."""
        raise NotImplementedError

    @abstractmethod
    def to_dict(self):
        """Serialize the response to a dictionary for logging or APIs."""
        raise NotImplementedError

    @abstractmethod
    def __str__(self):
        """Human-readable response text."""
        raise NotImplementedError


class TextResponse(response):
    """Concrete response object that carries useful text and metadata."""

    def __init__(self, text, status="ok", action=None):
        self.text = text
        self.status = status
        self.action = action

    def speak(self):
        speak(self.text)
        return self.text

    def to_dict(self):
        return {
            "text": self.text,
            "status": self.status,
            "action": self.action,
        }

    def __str__(self):
        return self.text

    def __bool__(self):
        return bool(self.text)


def execute(command):

    command = command.lower()

    # ===============================
    # WHO ARE YOU
    # ===============================

    if (
        "who are you" in command
        or "who r u" in command
        or "hu r u" in command
        or "who are u" in command
    ):

        response = "I am Jarvis, your personal AI assistant created by Ritesh."

        speak(response)
        return response

    # ===============================
    # NAME
    # ===============================

    elif (
        "what is your name" in command
        or "what's your name" in command
        or "your name" in command
    ):

        response = "My name is Jarvis."

        speak(response)
        return response

    # ===============================
    # HELLO
    # ===============================

    elif "hello" in command or "hi" in command:

        response = "Hello Ritesh. How can I help you?"

        speak(response)
        return response

    # ===============================
    # HOW ARE YOU
    # ===============================

    elif "how are you" in command:

        response = "I am doing great."

        speak(response)
        return response

    # ===============================
    # CHROME
    # ===============================

    elif "open chrome" in command:

        response = "Opening Chrome"

        speak(response)

        os.system("start chrome")

        return response

    # ===============================
    # VS CODE
    # ===============================

    elif (
        "open vscode" in command
        or "open vs code" in command
        or "vscode" in command
        or "vs code" in command
    ):

        response = "Opening Visual Studio Code"

        speak(response)

        os.system("start code")

        return response

    # ===============================
    # NOTEPAD
    # ===============================

    elif "open notepad" in command:

        response = "Opening Notepad"

        speak(response)

        os.system("start notepad")

        return response

    # ===============================
    # PAINT
    # ===============================

    elif "open paint" in command:

        response = "Opening Paint"

        speak(response)

        os.system("start mspaint")

        return response

    # ===============================
    # CALCULATOR
    # ===============================

    elif (
        "calculator" in command
        or "calc" in command
    ):

        response = "Opening Calculator"

        speak(response)

        os.system("start calc")

        return response

    # ===============================
    # CMD
    # ===============================

    elif "open cmd" in command or "command prompt" in command:

        response = "Opening Command Prompt"

        speak(response)

        os.system("start cmd")

        return response

    # ===============================
    # SETTINGS
    # ===============================

    elif (
        "open settings" in command
        or "open setting" in command
        or command == "settings"
    ):

        response = "Opening Settings"

        speak(response)

        os.system("start ms-settings:")

        return response

    # ===============================
    # WEATHER
    # ===============================

    elif (
        "weather" in command
        or "temperature" in command
        or "mausam" in command
        or "temp" in command
        or "climate" in command
    ):
        city = None

        if " in " in command:
            city = command.split(" in ")[1].strip()

        weather = get_weather(city)

        if weather:

            response = (
                f"The weather in {weather['city']} is "
                f"{weather['description']}. "
                f"The temperature is {round(weather['temp'])} degrees Celsius. "
                f"Humidity is {weather['humidity']} percent."
            )

        else:

            response = "Sorry, I could not find that city."

        speak(response)

        return response

    # ===============================
    # GOOGLE SEARCH
    # ===============================

    elif (
        "search" in command
        or "google" in command
    ):

        query = command

        words = [
            "search",
            "google",
            "for",
            "on",
            "please"
        ]

        for word in words:
            query = query.replace(word, "")

        query = query.strip()

        if query == "":
            response = "What should I search for?"

        else:
            response = f"Searching Google for {query}"

            url = (
                "https://www.google.com/search?q="
                + urllib.parse.quote(query)
            )

            webbrowser.open(url)

        speak(response)

        return response
    # ===============================
    # YOUTUBE SEARCH
    # ===============================

    elif (
        "youtube" in command
        or "play" in command
    ):

        query = command

        words = [
            "youtube",
            "play",
            "on",
            "search"
        ]

        for word in words:
            query = query.replace(word, "")

        query = query.strip()

        if query == "":
            response = "What should I search on YouTube?"

        else:
            response = f"Opening YouTube for {query}"

            url = (
                "https://www.youtube.com/results?search_query="
                + urllib.parse.quote(query)
            )

            webbrowser.open(url)

        speak(response)

        return response
# ===============================
# REMEMBER
# ===============================

    elif command.startswith("remember"):

        text = command.replace("remember", "").strip()

        if " is " in text:

            key, value = text.split(" is ", 1)

            key = key.strip()

            if key.startswith("my "):
                key = key[3:]

            value = value.strip()

            remember(key, value)

            response = f"I'll remember that your {key} is {value}."

        else:

            response = "Please say it like: Remember my favorite color is black."

        speak(response)

        return response

    # ===============================
    # RECALL
    # ===============================

    elif (
        command.startswith("what is my")
        or command.startswith("is my")
    ):

        key = command.replace("what is my", "")
        key = key.replace("is my", "")
        key = key.strip()

        value = recall(key)

        if value:

            response = f"Your {key} is {value}."

        else:

            response = f"I don't remember your {key} yet."

        speak(response)

        return response

    # ===============================
    # EXIT
    # ===============================

    elif "exit" in command:

        response = "Closing Jarvis"

        speak(response)

        return response

    # ===============================
    # AI
    # ===============================

    else:

        try:

            speak(thinking())

            answer = ask_ai(command)

            print("AI:", answer)

            speak(answer)

            return answer

        except Exception as e:

            print("AI Error:", e)

            response = "Sorry, I could not connect to the AI."

            speak(response)

            return response