#!/usr/bin/env python3
"""
tts.py — Text to Speech App
Features: Offline TTS (pyttsx3), Online TTS (gTTS), save as MP3, adjust speed/voice
Packages: pyttsx3, gTTS, pygame
Usage: python tts.py
"""

import os
import sys
from datetime import datetime

# ── PACKAGE CHECKS ────────────────────────────────────────────────────────────
try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    PYTTSX3_AVAILABLE = False

try:
    from gtts import gTTS
    GTTS_AVAILABLE = True
except ImportError:
    GTTS_AVAILABLE = False

try:
    import pygame
    pygame.mixer.init()
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False

# ── CONFIG ────────────────────────────────────────────────────────────────────
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio_output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

SEP  = "=" * 56
LINE = "-" * 56

# ── DISPLAY ───────────────────────────────────────────────────────────────────
def print_banner():
    print()
    print(SEP)
    print("         🔊  TEXT TO SPEECH APP  🔊")
    print("   Offline (pyttsx3) · Online (gTTS) · Save MP3")
    print(SEP)
    print()

    # show package status
    print("  Package Status:")
    print(f"  pyttsx3 (offline) : {'✔ Ready' if PYTTSX3_AVAILABLE else '✘ Not installed'}")
    print(f"  gTTS    (online)  : {'✔ Ready' if GTTS_AVAILABLE    else '✘ Not installed'}")
    print(f"  pygame  (player)  : {'✔ Ready' if PYGAME_AVAILABLE  else '✘ Not installed'}")
    print()

def print_help():
    print("  COMMANDS:")
    print("  speak <text>   -> Speak text offline    e.g. speak Hello world")
    print("  online <text>  -> Speak using gTTS      e.g. online Hello world")
    print("  save <text>    -> Save text as MP3      e.g. save Good morning")
    print("  file           -> Speak contents of a text file")
    print("  voices         -> List available offline voices")
    print("  speed <n>      -> Set speech speed      e.g. speed 150")
    print("  voice <id>     -> Change voice          e.g. voice 1")
    print("  help           -> Show this menu")
    print("  quit           -> Exit")
    print()

# ── OFFLINE TTS (pyttsx3) ─────────────────────────────────────────────────────
def get_engine():
    """Get configured pyttsx3 engine."""
    if not PYTTSX3_AVAILABLE:
        print("\n  pyttsx3 not installed. Run: pip install pyttsx3\n")
        return None
    engine = pyttsx3.init()
    return engine

def speak_offline(text, rate=175, voice_id=None):
    engine = get_engine()
    if not engine:
        return

    engine.setProperty("rate", rate)

    voices = engine.getProperty("voices")
    if voice_id is not None and voice_id < len(voices):
        engine.setProperty("voice", voices[voice_id].id)

    print(f"\n  Speaking (offline): \"{text[:60]}{'...' if len(text)>60 else ''}\"\n")
    engine.say(text)
    engine.runAndWait()

def list_voices():
    engine = get_engine()
    if not engine:
        return

    voices = engine.getProperty("voices")
    print(f"\n  Available voices ({len(voices)} found):\n")
    for i, voice in enumerate(voices):
        name = voice.name
        lang = voice.languages[0] if voice.languages else "unknown"
        print(f"  [{i}] {name}  |  {lang}")
    print()
    print("  Use 'voice <id>' to switch   e.g. voice 1\n")

# ── ONLINE TTS (gTTS) ─────────────────────────────────────────────────────────
def speak_online(text, save=False):
    if not GTTS_AVAILABLE:
        print("\n  gTTS not installed. Run: pip install gTTS\n")
        return

    print(f"\n  Generating audio (online): \"{text[:60]}{'...' if len(text)>60 else ''}\"")
    print("  Please wait...\n")

    try:
        tts = gTTS(text=text, lang="en", slow=False)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename  = f"speech_{timestamp}.mp3"
        filepath  = os.path.join(OUTPUT_DIR, filename)

        tts.save(filepath)
        print(f"  Saved to: {filepath}")

        if save:
            print(f"  File saved! ✔\n")
        else:
            play_audio(filepath)

    except Exception as e:
        print(f"\n  Error: {e}")
        print("  Make sure you're connected to the internet.\n")

def save_as_mp3(text):
    speak_online(text, save=True)

# ── AUDIO PLAYER ──────────────────────────────────────────────────────────────
def play_audio(filepath):
    """Play an MP3 file using pygame."""
    if not PYGAME_AVAILABLE:
        print(f"  pygame not installed — file saved at:\n  {filepath}")
        print("  Install pygame to play: pip install pygame\n")
        return

    try:
        pygame.mixer.music.load(filepath)
        pygame.mixer.music.play()
        print("  Playing audio... (press Enter to stop)")
        input()
        pygame.mixer.music.stop()
    except Exception as e:
        print(f"  Playback error: {e}\n")

# ── FILE READER ───────────────────────────────────────────────────────────────
def speak_file(engine_choice="offline", rate=175):
    filepath = input("\n  Enter file path (.txt): ").strip().strip('"')
    filepath = os.path.expanduser(filepath)

    if not os.path.exists(filepath):
        print(f"\n  File not found: {filepath}\n")
        return

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read().strip()
    except Exception as e:
        print(f"\n  Could not read file: {e}\n")
        return

    if not text:
        print("\n  File is empty.\n")
        return

    word_count = len(text.split())
    print(f"\n  File loaded: {word_count} words")

    choice = input("  Speak (s) or Save as MP3 (m)? [s]: ").strip().lower() or "s"

    if choice == "m":
        speak_online(text, save=True)
    else:
        if engine_choice == "online" and GTTS_AVAILABLE:
            speak_online(text)
        else:
            speak_offline(text, rate=rate)

# ── MAIN LOOP ─────────────────────────────────────────────────────────────────
def main():
    print_banner()
    print_help()

    rate     = 175    # words per minute
    voice_id = 0      # default voice index

    while True:
        try:
            raw = input("tts> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n  Goodbye! 🔊\n")
            break

        if not raw:
            continue

        # split only first word as command
        parts = raw.split(None, 1)
        cmd   = parts[0].lower()
        text  = parts[1].strip() if len(parts) > 1 else ""

        if cmd in ("quit", "exit", "q"):
            print("\n  Goodbye! 🔊\n")
            break

        elif cmd == "help":
            print_help()

        elif cmd == "speak":
            if not text:
                print("\n  Usage: speak <text>   e.g. speak Hello world\n")
            else:
                speak_offline(text, rate=rate, voice_id=voice_id)

        elif cmd == "online":
            if not text:
                print("\n  Usage: online <text>   e.g. online Hello world\n")
            else:
                speak_online(text)

        elif cmd == "save":
            if not text:
                print("\n  Usage: save <text>   e.g. save Good morning\n")
            else:
                save_as_mp3(text)

        elif cmd == "file":
            speak_file(rate=rate)

        elif cmd == "voices":
            list_voices()

        elif cmd == "speed":
            if not text or not text.isdigit():
                print("\n  Usage: speed <number>   e.g. speed 150\n")
                print("  Normal speed is 175. Slow = 100, Fast = 250\n")
            else:
                rate = int(text)
                print(f"\n  Speed set to {rate} words per minute.\n")

        elif cmd == "voice":
            if not text or not text.isdigit():
                print("\n  Usage: voice <id>   e.g. voice 1\n")
                print("  Type 'voices' to see available voices.\n")
            else:
                voice_id = int(text)
                print(f"\n  Voice #{voice_id} selected. Try 'speak Hello' to test it.\n")

        else:
            print(f"\n  Unknown command '{cmd}'. Type 'help'.\n")

if __name__ == "__main__":
    main()