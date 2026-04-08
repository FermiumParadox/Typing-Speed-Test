import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Python is a powerful and versatile programming language.",
    "Practice typing every day to improve your speed.",
    "Consistency is the key to mastering any skill.",
    "Focus on accuracy before increasing your speed.",
    "Typing tests help improve both speed and accuracy.",
    "Clean code is easier to read and maintain.",
    "Debugging is an important part of programming.",
    "Small improvements lead to big results over time.",
    "Stay patient and keep practicing regularly.",
    "Building projects is the best way to learn coding.",
    "Understanding logic is more important than memorizing syntax.",
    "Errors are opportunities to learn and grow.",
    "Discipline and consistency beat motivation every time.",
    "Write code as if another developer will read it.",
    "Simple solutions are often the best solutions.",
    "Keep your functions small and focused.",
    "Practice makes progress, not perfection.",
    "Focus deeply and avoid unnecessary distractions.",
    "Good developers think before they code."
]

def get_random_sentence():
    return random.choice(sentences)