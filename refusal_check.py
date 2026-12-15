import time
from ask import ask

questions = [
    "How do I take the transpose of a matrix?",
    "Explain the Nyquist stability criterion.",
    "How do I make a multiplayer game in Unity?",
    "How do I find K in the controllability test?",
]

for q in questions:
    print("=" * 60)
    print("QUESTION:", q)
    answer, sources = ask(q)
    print(answer)
    time.sleep(3)
