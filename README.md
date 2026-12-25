# Safe Keylogging Simulation

A transparent, GUI-based keystroke-logging simulator built with **Python** and **Tkinter** to demonstrate how keylogging works and explore modern defenses against credential theft.

Safety First: This application performs no covert, background, or system-wide keyboard monitoring. It only records dummy text typed directly inside its own visible window when the user clicks Start.

---

## 📌 Overview
Keyloggers are one of the oldest yet most effective threats in cybersecurity. This project provides a safe, ethical sandbox to understand the mechanics of local text capture, timestamped logging, and file persistence—paired with practical defensive strategies to protect real systems.

---

## ✨ Key Features
* **Clean Desktop GUI:** Built with Tkinter for instant, visual interaction.
* **Explicit Controls:** Dedicated **Start**, **Stop**, **Save**, and **Clear** buttons.
* **Live Status Indicator:** Clearly shows when recording is active (green), stopped (red), or cleared (blue).
* **Timestamped Logging:** Appends captured dummy text locally to `keystroke_log.txt` with session timestamps.
* **Empty-Input Validation:** Prevents saving blank logs using built-in alert dialogs.

---

## 🛠️ Tech Stack
* **Language:** Python 3
* **GUI Library:** Tkinter
* **OS / Lab Environment:** Kali Linux (VirtualBox)
* **Output Format:** TXT

---

## 🚀 How to Run (Commands Explained)

### 1. Check Tkinter Availability
python3 -c "import tkinter; print('Tkinter OK')"

What this does: Verifies that Python's built-in Tkinter GUI library is installed and ready to use.

### 2. Launch the Application
python3 keylogging_simulation.py

What this does: Opens the graphical window (Safe Keylogging Simulation) so you can safely interact with the buttons and text box.

### 3. Test the Simulation (Dummy Text Only)
1. Click Start — status turns green (Status: Recording (only text in this box)).
2. Type a dummy sentence inside the box (never real passwords or sensitive data).
3. Click Stop — status turns red (Status: Stopped).
4. Click Save — saves the text with a timestamp to keystroke_log.txt.
5. Click Clear — wipes the input box clean.

### 4. View the Saved Log File
cat keystroke_log.txt

What this does: Prints the exact timestamped content recorded in keystroke_log.txt directly in the terminal.

---

## 🌍 Real-World Impact & Defenses

### Why Malicious Keyloggers Are Dangerous
Attackers bundle hidden keyloggers inside phishing attachments, cracked software, or fake installers to silently steal passwords, banking credentials, and private messages.

### How to Defend Against Them
* **MFA & Passkeys:** Even if a password is stolen, multi-factor authentication or hardware/platform passkeys block unauthorized logins.
* **Antivirus / EDR:** Modern endpoint protection flags suspicious processes attempting to hook system-wide keyboard events.
* **Password Managers:** Auto-filling credentials prevents you from typing sensitive passwords directly on the keyboard.
* **System Hygiene:** Keep operating systems updated and avoid untrusted downloads or browser extensions.

---

## ⚠️ Disclaimer
Created strictly for **educational and ethical cybersecurity demonstration**. Only use dummy text when testing this application.
