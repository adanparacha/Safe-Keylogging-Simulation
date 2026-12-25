import tkinter as tk
from tkinter import messagebox
from datetime import datetime

LOG_FILE = "keystroke_log.txt"
is_recording = False

def start_recording():
    global is_recording
    is_recording = True
    status_label.config(text="Status: Recording (only text in this box)", fg="green")

def stop_recording():
    global is_recording
    is_recording = False
    status_label.config(text="Status: Stopped", fg="red")

def save_log():
    content = text_area.get("1.0", tk.END).strip()
    if not content:
        messagebox.showwarning("Empty", "No text to save!")
        return
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"\n--- Session Saved: {timestamp} ---\n{content}\n")
    messagebox.showinfo("Saved", f"Text saved to {LOG_FILE}")

def clear_text():
    text_area.delete("1.0", tk.END)
    status_label.config(text="Status: Cleared", fg="blue")

# GUI Window Setup
root = tk.Tk()
root.title("Safe Keylogging Simulation (Controlled Demo)")
root.geometry("500x380")

tk.Label(root, text="Safe Keylogging Simulation", font=("Arial", 14, "bold")).pack(pady=8)
status_label = tk.Label(root, text="Status: Stopped", fg="red", font=("Arial", 10))
status_label.pack()

text_area = tk.Text(root, height=10, width=55, font=("Arial", 10))
text_area.pack(pady=10, padx=10)

# Buttons Frame
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Start", width=10, bg="#4CAF50", fg="white", command=start_recording).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Stop", width=10, bg="#f44336", fg="white", command=stop_recording).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Save", width=10, bg="#2196F3", fg="white", command=save_log).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Clear", width=10, bg="#9E9E9E", fg="white", command=clear_text).grid(row=0, column=3, padx=5)


# Run app
root.mainloop()
