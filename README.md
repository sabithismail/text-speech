# 🔊 Text to Speech App

A command-line text-to-speech app that converts any text or file into spoken audio.
Supports both offline (pyttsx3) and online (Google TTS) engines — save output as MP3!

---

## ✨ Features

| Feature | Detail |
|---|---|
| **Offline TTS** | pyttsx3 — works without internet |
| **Online TTS** | gTTS (Google) — better, more natural voice |
| **Save as MP3** | Save any speech to an MP3 file |
| **Read files** | Speak contents of any .txt file |
| **Multiple voices** | Switch between system voices |
| **Speed control** | Adjust speech rate (slow/normal/fast) |
| **Auto saves** | All online audio saved to `audio_output/` folder |

---

## 📦 Installation

```bash
pip install pyttsx3 gTTS pygame
```

---

## 🚀 How to Run

```bash
python tts.py
```

---

## 🖥️ Usage

```
tts> speak Hello, my name is Sabith!   -> speak offline
tts> online Good morning everyone      -> speak with Google voice
tts> save Today is a great day         -> save as MP3 file
tts> file                              -> speak a .txt file
tts> voices                            -> list available voices
tts> speed 120                         -> slower speech
tts> speed 220                         -> faster speech
tts> voice 1                           -> switch to voice #1
tts> help                              -> show all commands
tts> quit                              -> exit
```

---

## 📁 Project Structure

```
text-to-speech-app/
├── tts.py               ← main script
├── audio_output/        ← saved MP3 files go here
└── README.md
```

---

## 🌱 Ideas to Extend

- [ ] Add a tkinter GUI with text area
- [ ] Support PDF reading (pdfplumber)
- [ ] Language selection for gTTS (Hindi, French, etc.)
- [ ] Audio speed control during playback

---

## 📄 License

MIT — free to use, modify, and share.