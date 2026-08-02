import threading
from boot import BootScreen
from gui import JarvisGUI
from voice import listen
from commands import execute


class Jarvis:

    def __init__(self):
        self.gui = JarvisGUI()

    def assistant(self):

        while True:

            self.gui.set_status("🎤 Listening...")

            command = listen()

            if not command:
                continue

            self.gui.show_user(command)

            self.gui.set_status("🤔 Thinking...")

            response = execute(command)

            if response:
                self.gui.show_jarvis(response)

            self.gui.set_status("🟢 Ready")

            if command == "exit":
                break

    def run(self):

        threading.Thread(
            target=self.assistant,
            daemon=True
        ).start()

        self.gui.run()


if __name__ == "__main__":

    boot = BootScreen()

    boot.start()

    Jarvis().run()