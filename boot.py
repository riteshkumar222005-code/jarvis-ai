import customtkinter as ctk
import time


class BootScreen:

    def __init__(self, root):

        self.root = root

        self.frame = ctk.CTkFrame(
            self.root,
            fg_color="#050816"
        )
        self.frame.pack(fill="both", expand=True)

        self.label = ctk.CTkLabel(
            self.frame,
            text="JARVIS",
            font=("Arial", 40, "bold"),
            text_color="#00E5FF"
        )
        self.label.pack(pady=(70, 20))

        self.status = ctk.CTkLabel(
            self.frame,
            text="Initializing...",
            font=("Arial", 18),
            text_color="white"
        )
        self.status.pack(pady=20)

        self.progress = ctk.CTkProgressBar(
            self.frame,
            width=500
        )
        self.progress.pack(pady=20)

        self.progress.set(0)

    def start(self):

        steps = [
            ("Loading Voice Engine...", 0.2),
            ("Loading Weather...", 0.4),
            ("Loading AI Core...", 0.6),
            ("Loading GUI...", 0.8),
            ("Welcome Ritesh", 1.0)
        ]

        for text, value in steps:

            self.status.configure(text=text)
            self.progress.set(value)

            self.root.update()

            time.sleep(0.8)

        self.frame.destroy()