import random

THINKING = [
    "Let me think.",
    "One moment.",
    "Checking that for you.",
    "Working on it.",
    "Just a second.",
    "Analyzing your request."
]

def thinking():
    return random.choice(THINKING)