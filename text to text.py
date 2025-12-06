#!/usr/bin/env python3
"""
Simple CLI Personal Assistant for 'Mahnoor'.
No external libraries required — runs with standard Python 3.
Features:
 - Greetings and profile info (name, fav color, skills, education)
 - Small help menu with supported commands
 - Handles 'bye' by replying: "by khy. Take care khy!"
 - Robust input handling and error catching so it won't crash unexpectedly
"""

from datetime import datetime
import sys
import json
import os

# Profile (as requested)
PROFILE = {
    "name": "Mahnoor",
    "favorite_color": "black",
    "skills": ["AI expert"],
    "education": "BSCS 7th semester"
}

# File to optionally save chats (simple persistence)
CHAT_LOG = "assistant_chat_log.json"

def safe_print(*args, **kwargs):
    """Print wrapper to avoid Unicode/encoding issues on some terminals."""
    try:
        print(*args, **kwargs)
    except UnicodeEncodeError:
        # fallback: encode each arg
        safe_args = []
        for a in args:
            try:
                safe_args.append(str(a))
            except Exception:
                safe_args.append(repr(a))
        print(" ".join(safe_args), **{k:v for k,v in kwargs.items() if k!="sep"})

def load_chat_log():
    if not os.path.exists(CHAT_LOG):
        return []
    try:
        with open(CHAT_LOG, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def save_chat_log(log):
    try:
        with open(CHAT_LOG, "w", encoding="utf-8") as f:
            json.dump(log, f, ensure_ascii=False, indent=2)
    except Exception as e:
        safe_print("Warning: couldn't save chat log:", e)

def log_message(sender, message):
    log = load_chat_log()
    log.append({
        "time": datetime.utcnow().isoformat() + "Z",
        "sender": sender,
        "message": message
    })
    save_chat_log(log)

def show_welcome():
    safe_print("Salaam! Main Mahnoor ki personal assistant hoon. (type 'help' for commands)")
    safe_print(f"User: {PROFILE['name']} | Fav color: {PROFILE['favorite_color']} | Skills: {', '.join(PROFILE['skills'])} | Education: {PROFILE['education']}")

def show_help():
    safe_print("""
Available commands (type any one word or a short sentence):
 - hello / hi / salaam        : Assistant greets you
 - profile                    : Show profile info
 - color                      : Show favourite color
 - skills                     : Show skills
 - education                  : Show education status
 - time                       : Show current time (local)
 - help                       : Show this help
 - clear log                  : Clear saved chat log
 - exit / quit / bye          : Exit assistant (special custom reply for 'bye')
You can also type normal sentences; assistant will try to respond simply.
""")

def handle_input(user_input: str):
    text = user_input.strip().lower()

    # Logging user input
    log_message("user", user_input)

    # Detect bye first (custom response as requested)
    if any(word in text for word in ("bye", "by", "bey")):
        response = "by khy. Take care khy!"
        safe_print(response)
        log_message("assistant", response)
        return "exit"  # signal to quit

    if text in ("hello", "hi", "salaam", "hey"):
        response = f"Hello {PROFILE['name']}! Kaise ho?"
        safe_print(response)
        log_message("assistant", response)
        return

    if "profile" in text:
        response = f"Name: {PROFILE['name']}\nFavorite color: {PROFILE['favorite_color']}\nSkills: {', '.join(PROFILE['skills'])}\nEducation: {PROFILE['education']}"
        safe_print(response)
        log_message("assistant", response)
        return

    if "color" in text or "fav" in text or "favorite" in text:
        response = f"Your favorite color is {PROFILE['favorite_color']}."
        safe_print(response)
        log_message("assistant", response)
        return

    if "skill" in text or "skills" in text:
        response = f"Skills: {', '.join(PROFILE['skills'])}."
        safe_print(response)
        log_message("assistant", response)
        return

    if "educat" in text or "bscs" in text or "semester" in text:
        response = f"Education: {PROFILE['education']}."
        safe_print(response)
        log_message("assistant", response)
        return

    if "time" in text or "date" in text:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        response = f"Local time: {now}"
        safe_print(response)
        log_message("assistant", response)
        return

    if text in ("help", "?"):
        show_help()
        return

    if "clear log" in text:
        save_chat_log([])
        response = "Chat log cleared."
        safe_print(response)
        log_message("assistant", response)
        return

    # generic fallback responses
    if any(word in text for word in ("how", "what", "why", "when")):
        response = "Acha sawal! Filhaal main seedha jawab nahi de sakti magar yeh profile info check kar sakti hoon. Type 'profile' ya 'help'."
        safe_print(response)
        log_message("assistant", response)
        return

    # Short friendly fallback
    response = "Mujhe samajh nahi aaya — 'help' likho commands dekhne ke liye."
    safe_print(response)
    log_message("assistant", response)
    return

def main_loop():
    show_welcome()
    show_help()
    try:
        while True:
            try:
                user_input = input("\nYou: ")
            except EOFError:
                # Ctrl-D or pipe closed
                safe_print("\nEOF received — exiting. Bye!")
                break
            except KeyboardInterrupt:
                safe_print("\nKeyboard interrupt — exiting. Bye!")
                break

            if not user_input.strip():
                continue

            result = handle_input(user_input)
            if result == "exit":
                break

    finally:
        safe_print("Assistant terminated. Khay! Take care khy.")
        log_message("assistant", "Assistant terminated.")

if __name__ == "__main__":
    main_loop()
