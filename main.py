import tkinter as tk
import time

from sentences import get_random_sentence

# ── App state ────────────────────────────────────────────────────────────────

root = tk.Tk()
root.title("Typing Speed Test")
root.geometry("700x450")

sentence = get_random_sentence()
start_time = None

# ── Core logic ───────────────────────────────────────────────────────────────

def start_timer(event):
    """Begin timing on the first keypress; clear any previous result."""
    global start_time
    if start_time is None:
        start_time = time.time()
        result_label.config(text="")


def submit_test():
    """Evaluate the typed text and display WPM and accuracy."""
    global start_time, sentence

    if start_time is None:
        result_label.config(text="Start typing first!")
        return

    typed_text = text_entry.get("1.0", tk.END).strip().lower()
    target_text = sentence.lower()

    # Guard: minimum input length
    if len(typed_text.split()) < 3:
        _reset_entry("Type at least 3 words!")
        return

    end_time = time.time()
    elapsed = end_time - start_time

    # Guard: unrealistically fast submission
    if elapsed < 2:
        _reset_entry("Type for longer!")
        return

    # Count correctly typed characters
    typed_words = typed_text.split()
    target_words = target_text.split()
    total_chars = len(target_text.replace(" ", ""))
    correct_chars = 0
    target_index = 0

    for typed_word in typed_words:
        while target_index < len(target_words):
            actual_word = target_words[target_index]
            target_index += 1
            if typed_word == actual_word:
                correct_chars += sum(
                    t == a for t, a in zip(typed_word, actual_word)
                )
                break

    accuracy = (correct_chars / total_chars) * 100
    wpm = (len(typed_text) / 5 / elapsed) * 60

    result_label.config(text=f"Accuracy: {accuracy:.2f}%  |  WPM: {wpm:.2f}")

    # Advance to a new (different) sentence
    new_sentence = get_random_sentence()
    while new_sentence == sentence:
        new_sentence = get_random_sentence()
    sentence = new_sentence
    sentence_label.config(text=sentence)

    _reset_entry()


def _reset_entry(message=""):
    """Clear the text box, reset the timer, and optionally show a message."""
    global start_time
    start_time = None
    if message:
        result_label.config(text=message)
    text_entry.delete("1.0", tk.END)
    text_entry.focus()


def handle_enter(event):
    """Submit on Enter instead of inserting a newline."""
    submit_test()
    return "break"

# ── UI layout ────────────────────────────────────────────────────────────────

# Title
title_label = tk.Label(
    root,
    text="Typing Speed Test",
    font=("Helvetica", 40, "bold"),
)
title_label.pack(pady=15)

# Target sentence
sentence_label = tk.Label(
    root,
    text=sentence,
    font=("Helvetica", 24),
    wraplength=600,
)
sentence_label.pack(pady=20)

# Input box
text_entry = tk.Text(root, height=5, width=70, font=("Helvetica", 15))
text_entry.pack(pady=10)
text_entry.bind("<KeyPress>", start_timer)
text_entry.bind("<Return>", handle_enter)

# Submit button (canvas-based for custom styling)
canvas = tk.Canvas(root, width=220, height=70, highlightthickness=0)
canvas.pack(pady=10)

BTN_COLOR_DEFAULT = "#4A90E2"
BTN_COLOR_HOVER   = "#357ABD"

button_rect = canvas.create_rectangle(
    0, 0, 220, 70,
    fill=BTN_COLOR_DEFAULT,
    outline="",
)
button_text = canvas.create_text(
    110, 35,
    text="Submit",
    font=("Helvetica", 20, "bold"),
    fill="white",
)


def on_button_click(event):
    if 0 <= event.x <= 220 and 0 <= event.y <= 70:
        submit_test()

def on_enter(event):
    canvas.itemconfig(button_rect, fill=BTN_COLOR_HOVER)

def on_leave(event):
    canvas.itemconfig(button_rect, fill=BTN_COLOR_DEFAULT)


canvas.bind("<Button-1>", on_button_click)
canvas.bind("<Enter>", on_enter)
canvas.bind("<Leave>", on_leave)

# Result display
result_label = tk.Label(
    root,
    text="",
    font=("Helvetica", 16, "bold"),
    fg="green",
)
result_label.pack(pady=10)

# ── Run ──────────────────────────────────────────────────────────────────────

root.mainloop()