import tkinter as tk
from tkinter import filedialog
import sounddevice as sd
from scipy.io.wavfile import write
from playsound import playsound

fs = 44100  # Sample rate
filename = None

def choose_file():
    global filename
    filename = filedialog.asksaveasfilename(
        defaultextension=".wav",
        filetypes=[("WAV files", "*.wav")],
        title="Save recording as..."
    )
    if filename:
        status_label.config(text=f"File selected: {filename}")
    else:
        status_label.config(text="No file selected")

def record_audio():
    global filename
    if not filename:
        status_label.config(text="⚠️ Please choose a file first")
        return

    try:
        seconds = int(duration_entry.get())
    except ValueError:
        status_label.config(text="⚠️ Enter a valid number")
        return

    status_label.config(text=f"Recording {seconds} seconds...")
    window.update()

    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=2)
    sd.wait()
    write(filename, fs, recording)
    status_label.config(text=f"✅ Saved as {filename}")

def play_audio():
    global filename
    if not filename:
        status_label.config(text="⚠️ No file selected")
        return
    try:
        status_label.config(text="▶️ Playing audio...")
        playsound(filename)
        status_label.config(text="Playback finished")
    except Exception:
        status_label.config(text="⚠️ Could not play audio")

# GUI setup
window = tk.Tk()
window.title("Voice Recorder GUI")
window.geometry("400x250")

title_label = tk.Label(window, text="🎙️ Voice Recorder", font=("Arial", 14))
title_label.pack(pady=10)

duration_label = tk.Label(window, text="Enter duration (seconds):")
duration_label.pack()
duration_entry = tk.Entry(window)
duration_entry.insert(0, "5")
duration_entry.pack(pady=5)

choose_button = tk.Button(window, text="Choose Save Location", command=choose_file)
choose_button.pack(pady=5)

record_button = tk.Button(window, text="Start Recording", command=record_audio)
record_button.pack(pady=10)

play_button = tk.Button(window, text="Play Recording", command=play_audio)
play_button.pack(pady=10)

status_label = tk.Label(window, text="Ready")
status_label.pack(pady=10)

window.mainloop()
