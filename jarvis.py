import threading
import customtkinter as ctk

from boot import BootScreen
from gui import JarvisGUI
from voice import listen
from commands import execute
from speak import speak
from datetime import datetime


class Jarvis:

    def __init__(self, root):
        self.gui = JarvisGUI(root)

    def startup(self):

        hour = datetime.now().hour

        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"

        message = (
            f"{greeting}, Ritesh. "
            "Systems are online. "
            "All modules are working perfectly. "
            "How can I help you today?"
        )

        speak(message)
        self.gui.show_jarvis(message)

    def assistant(self):

        while True:

            command = listen()

            if not command:
                continue

            self.gui.root.after(
                0,
                lambda c=command: self.gui.show_user(c)
            )

            response = execute(command)

            if response:
                self.gui.root.after(
                    0,
                    lambda r=response: self.gui.show_jarvis(r)
                )

            if "exit" in command:
                break

    def run(self):

        self.startup()

        threading.Thread(
            target=self.assistant,
            daemon=True
        ).start()

        self.gui.run()


if __name__ == "__main__":

    root = ctk.CTk()

    root.geometry("900x600")
    root.title("JARVIS AI")
    root.configure(fg_color="#050816")

    boot = BootScreen(root)

    boot.start()

    Jarvis(root).run()