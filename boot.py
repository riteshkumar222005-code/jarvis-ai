import customtkinter as ctk
import time


class BootScreen:

    def __init__(self):

        self.root = ctk.CTk()
        self.root.title("Initializing JARVIS")
        self.root.geometry("700x350")
        self.root.configure(fg_color="#050816")

        self.label = ctk.CTkLabel(
            self.root,
            text="JARVIS",
            font=("Arial", 36, "bold"),
            text_color="#00E5FF"
        )
        self.label.pack(pady=30)

        self.status = ctk.CTkLabel(
            self.root,
            text="Initializing...",
            font=("Arial", 18)
        )
        self.status.pack(pady=20)

        self.progress = ctk.CTkProgressBar(
            self.root,
            width=500
        )

        self.progress.pack(pady=20)
        self.progress.set(0)

    def start(self):

        steps = [

            ("Loading Voice Engine...",0.2),

            ("Loading Weather...",0.4),

            ("Loading AI Core...",0.6),

            ("Loading GUI...",0.8),

            ("Welcome Ritesh",1.0)

        ]

        for text,value in steps:

            self.status.configure(text=text)

            self.progress.set(value)

            self.root.update()

            time.sleep(0.8)

        self.root.destroy()