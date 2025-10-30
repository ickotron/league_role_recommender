import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, ImageEnhance
import requests
import io
import threading
import time
import pygame  # for sound effects

from riot_api import get_champion_data
from data_processing import ROLE_TAGS

# -------------------------------
#  Constants
# -------------------------------
ICON_URL = "https://ddragon.leagueoflegends.com/cdn/14.21.1/img/champion/{}.png"
BACKGROUND_URL = "https://ddragon.leagueoflegends.com/cdn/img/champion/splash/Ahri_0.jpg"
SOUND_FILE = "ping.mp3"  # make sure this exists in the project folder

# -------------------------------
#  Sound setup (pygame)
# -------------------------------
pygame.mixer.init()

def play_ping():
    """Play a soft ping sound for each champion reveal."""
    try:
        sound = pygame.mixer.Sound(SOUND_FILE)
        sound.set_volume(0.4)
        sound.play()
    except Exception:
        pass  # don’t crash if sound missing


# -------------------------------
#  Helper Functions
# -------------------------------
def get_icon_image(champion_name):
    """Fetch a champion's icon from Data Dragon."""
    try:
        url = ICON_URL.format(champion_name)
        response = requests.get(url)
        response.raise_for_status()
        img_data = response.content
        img = Image.open(io.BytesIO(img_data))
        img = img.resize((80, 80))
        return ImageTk.PhotoImage(img)
    except Exception:
        return None


def get_background_image():
    """Fetch a League splash art image for the background (online)."""
    try:
        response = requests.get(BACKGROUND_URL)
        response.raise_for_status()
        img_data = response.content
        img = Image.open(io.BytesIO(img_data))
        img = img.resize((420, 480))
        enhancer = ImageEnhance.Brightness(img)
        img = enhancer.enhance(0.3)  # darken so UI is readable
        return ImageTk.PhotoImage(img)
    except Exception:
        return None


def fade_in(window, step=0.05, delay=0.03):
    """Smooth fade-in for the entire window."""
    alpha = 0.0
    while alpha < 1.0:
        alpha += step
        window.attributes("-alpha", alpha)
        time.sleep(delay)


# -------------------------------
#  Spinner Animation (safe)
# -------------------------------
def start_spinner(parent):
    """Creates and starts a loading spinner label safely."""
    spinner = tk.Label(
        parent,
        text="⏳ Loading...",
        fg="gold",
        bg="#101010",
        font=("Helvetica", 12, "italic")
    )
    spinner.pack(pady=20)

    running = True

    def animate():
        symbols = ["⏳", "⌛", "🌀", "💫"]
        i = 0
        while running:
            try:
                spinner.config(text=f"{symbols[i % len(symbols)]} Loading...")
            except tk.TclError:
                break
            i += 1
            time.sleep(0.3)

    thread = threading.Thread(target=animate, daemon=True)
    thread.start()

    def stop():
        nonlocal running
        running = False
        try:
            spinner.destroy()
        except tk.TclError:
            pass

    return spinner, stop


# -------------------------------
#  GUI Logic
# -------------------------------
def show_recommendations(role):
    """Display champion recommendations with fade-in + sound."""
    for widget in result_frame.winfo_children():
        widget.destroy()

    spinner, stop_spinner = start_spinner(result_frame)

    def load_champions():
        tags_for_role = ROLE_TAGS.get(role, [])
        filtered = [
            (name, data.get("tags", []))
            for name, data in champions.items()
            if any(tag in tags_for_role for tag in data.get("tags", []))
        ]
        filtered.sort(key=lambda x: x[0])
        top3 = filtered[:3]

        # Simulate load delay
        time.sleep(1.2)

        result_frame.after(0, stop_spinner)

        def display_results():
            label = tk.Label(
                result_frame,
                text=f"🔥 Recommended {role.capitalize()} Champions",
                font=("Helvetica", 14, "bold"),
                fg="gold",
                bg="#101010"
            )
            label.pack(pady=10)

            def reveal_one(index=0):
                if index >= len(top3):
                    return
                name, tags = top3[index]

                champ_frame = tk.Frame(result_frame, bg="#1e1e1e")
                champ_frame.pack(pady=5, padx=10, fill="x")

                img = get_icon_image(name)
                if img:
                    icon_label = tk.Label(champ_frame, image=img, bg="#1e1e1e")
                    icon_label.pack(side="left", padx=10)
                    champ_frame.image = img

                info = f"{name}\n({', '.join(tags)})"
                text_label = tk.Label(
                    champ_frame,
                    text=info,
                    fg="white",
                    bg="#1e1e1e",
                    font=("Helvetica", 12)
                )
                text_label.pack(side="left", anchor="w")

                play_ping()  # sound per champ

                # Schedule next champion fade-in
                result_frame.after(350, lambda: reveal_one(index + 1))

            reveal_one()

        result_frame.after(0, display_results)

    threading.Thread(target=load_champions, daemon=True).start()


# -------------------------------
#  Main App Setup
# -------------------------------
champions = get_champion_data()

root = tk.Tk()
root.title("League Role Recommender")
root.geometry("420x480")
root.configure(bg="#0a0a0a")
root.attributes("-alpha", 0.0)

# Background (online)
bg_image = get_background_image()
if bg_image:
    bg_label = tk.Label(root, image=bg_image)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    bg_label.image = bg_image

# Overlay UI
overlay = tk.Frame(root, bg="", highlightthickness=0)
overlay.place(x=0, y=0, relwidth=1, relheight=1)

# Title
title_label = tk.Label(
    overlay,
    text="🧙 League Role Recommender",
    font=("Helvetica", 16, "bold"),
    fg="gold",
    bg="#000000"
)
title_label.pack(pady=20)

# Buttons
button_frame = tk.Frame(overlay, bg="#000000")
button_frame.pack(pady=10)

for role in ["top", "jungle", "mid", "adc", "support"]:
    btn = ttk.Button(
        button_frame,
        text=role.capitalize(),
        command=lambda r=role: show_recommendations(r)
    )
    btn.pack(side="left", padx=8, pady=5)

# Results
result_frame = tk.Frame(overlay, bg="#101010")
result_frame.pack(fill="both", expand=True, padx=15, pady=15)

# Fade-in animation
threading.Thread(target=fade_in, args=(root,), daemon=True).start()

root.mainloop()
