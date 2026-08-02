import customtkinter as ctk
from tkinter import Canvas
import math
import time
import psutil
from weather import get_weather
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class JarvisGUI:

    def __init__(self):

        self.root = ctk.CTk()
        self.root.title("JARVIS AI")
        self.root.geometry("900x600")
        self.root.configure(fg_color="#050816")

        # Title
        self.title = ctk.CTkLabel(
            self.root,
            text="JARVIS",
            font=("Arial", 34, "bold"),
            text_color="#00E5FF"
        )
        self.title.pack(pady=20)

        # ==========================
        # LEFT INFO PANEL
        # ==========================

        self.info = ctk.CTkFrame(
            self.root,
            width=230,
            height=520,
            fg_color="#07111f",
            corner_radius=15
        )

        self.info.place(x=20, y=60)

        self.clock = ctk.CTkLabel(
            self.info,
            text="",
            font=("Consolas",22,"bold"),
            text_color="#00E5FF"
        )
        self.clock.pack(pady=15)

        self.date = ctk.CTkLabel(
            self.info,
            text="",
            font=("Arial",15),
            text_color="white"
        )
        self.date.pack()

        self.weather = ctk.CTkLabel(
            self.info,
            text="Loading Weather...",
            font=("Arial",15),
            justify="left"
        )
        self.weather.pack(pady=30)

        self.cpu = ctk.CTkLabel(
            self.info,
            text="CPU",
            font=("Arial",15)
        )
        self.cpu.pack(pady=10)

        self.ram = ctk.CTkLabel(
            self.info,
            text="RAM",
            font=("Arial",15)
        )
        self.ram.pack()

        self.battery = ctk.CTkLabel(
            self.info,
            text="Battery",
            font=("Arial",15)
        )
        self.battery.pack(pady=10)

        # Orb Canvas
        self.canvas = Canvas(
            self.root,
            width=300,
            height=300,
            bg="#050816",
            highlightthickness=0
        )
        self.canvas.pack()

        self.angle = 0
        self.orb_color = "#00E5FF"

        # Status
        self.status = ctk.CTkLabel(
            self.root,
            text="🟢 Ready",
            font=("Arial", 20),
            text_color="cyan"
        )
        self.status.pack(pady=20)

        # Conversation Box
        self.chatbox = ctk.CTkTextbox(
            self.root,
            width=700,
            height=180,
            font=("Consolas", 15)
        )
        self.chatbox.pack(pady=10)
        self.chatbox.insert("end", "Jarvis: Welcome Ritesh!\n")
        self.chatbox.configure(state="disabled")

        self.animate()
        self.animate()
        self.update_dashboard()
    # ---------------------------
    # Orb Animation
    # ---------------------------

    def animate(self):
        self.canvas.delete("all")

        cx = 150
        cy = 150
        rotation = self.angle
        # Pulse
        pulse = 8 * math.sin(math.radians(self.angle))

        # --------------------------
        # OUTER RING
        # --------------------------

        self.canvas.create_oval(
            cx-100-pulse,
            cy-100-pulse,
            cx+100+pulse,
            cy+100+pulse,
            outline="#0033AA",
            width=2
        )

        # --------------------------
        # MIDDLE RING
        # --------------------------

        self.canvas.create_oval(
            cx-80,
            cy-80,
            cx+80,
            cy+80,
            outline="#00E5FF",
            width=4
        )

        # --------------------------
        # INNER RING
        # --------------------------

        self.canvas.create_oval(
            cx-60,
            cy-60,
            cx+60,
            cy+60,
            outline="#66FFFF",
            width=2
        )
# --------------------------
# ROTATING ARC SEGMENTS
# --------------------------

        # --------------------------
        # ROTATING ARC SEGMENTS
        # --------------------------

        for start in [0, 90, 180, 270]:

            self.canvas.create_arc(
                cx-95,
                cy-95,
                cx+95,
                cy+95,
                start=start + rotation,
                extent=35,
                style="arc",
                outline="#00E5FF",
                width=4
            )

        for start in [45, 135, 225, 315]:

            self.canvas.create_arc(
                cx-70,
                cy-70,
                cx+70,
                cy+70,
                start=-(start + rotation),
                extent=25,
                style="arc",
                outline="#66FFFF",
                width=3
            )
        # --------------------------
        # CENTER CORE
        # --------------------------

        self.canvas.create_oval(
            cx-25,
            cy-25,
            cx+25,
            cy+25,
            fill=self.orb_color,
            outline=""
        )

        # --------------------------
        # SCANNING DOT
        # --------------------------

        x = cx + 80 * math.cos(math.radians(self.angle))
        y = cy + 80 * math.sin(math.radians(self.angle))

        self.canvas.create_oval(
            x-5,
            y-5,
            x+5,
            y+5,
            fill="#00FFFF",
            outline=""
        )

        # --------------------------
        # CROSSHAIR
        # --------------------------

        self.canvas.create_line(
            cx-120,
            cy,
            cx+120,
            cy,
            fill="#0A2A55"
        )

        self.canvas.create_line(
            cx,
            cy-120,
            cx,
            cy+120,
            fill="#0A2A55"
        )

        self.angle += 3

        self.root.after(30, self.animate)

    # ---------------------------
    # Status Update
    # ---------------------------

    def set_status(self, text):
        self.status.configure(text=text)

        if "Listening" in text:
            self.orb_color = "#00FF00"

        elif "Thinking" in text:
            self.orb_color = "#FFD700"

        elif "Speaking" in text:
            self.orb_color = "#00E5FF"

        else:
            self.orb_color = "#00E5FF"

    # ---------------------------
    # Chat Messages
    # ---------------------------

    def show_user(self, text):
        self.chatbox.configure(state="normal")
        self.chatbox.insert("end", f"\nYou: {text}\n")
        self.chatbox.configure(state="disabled")
        self.chatbox.see("end")

    def show_jarvis(self, text):

        self.chatbox.configure(state="normal")
        self.chatbox.insert("end", f"Jarvis: {text}\n")
        self.chatbox.configure(state="disabled")
        self.chatbox.see("end")
    # ---------------------------
    # Dashboard Update
    # ---------------------------

    def update_dashboard(self):

        now = time.strftime("%I:%M:%S %p")
        today = time.strftime("%d %B %Y")

        self.clock.configure(text=now)
        self.date.configure(text=today)

        # CPU
        self.cpu.configure(
            text=f"💻 CPU : {psutil.cpu_percent()}%"
        )

        # RAM
        self.ram.configure(
            text=f"🧠 RAM : {psutil.virtual_memory().percent}%"
        )

        # Battery
        battery = psutil.sensors_battery()

        if battery:
            self.battery.configure(
                text=f"🔋 Battery : {battery.percent}%"
            )
        else:
            self.battery.configure(
                text="🔋 Battery : N/A"
            )

        # Weather
        weather = get_weather()

        if weather:
            self.weather.configure(
                text=(
                    f"🌤 {weather['city']}\n\n"
                    f"{weather['temp']}°C\n"
                    f"{weather['description'].title()}"
                )
            )

        self.root.after(1000, self.update_dashboard)
    # ---------------------------

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = JarvisGUI()
    app.run()