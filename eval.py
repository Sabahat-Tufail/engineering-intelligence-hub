# (question, [(file, page), ...])  every pair that really answers it
tests = [
    # --- first set ---
    ("What are the four segments of MATLAB and Simulink code?", [("Lecture09.pdf", 6)]),
    (
        "What are poles and damping ratio in a second order system?",
        [("Lecture07.pdf", 6)],
    ),
    ("What is the idea of state feedback?", [("Lecture08.pdf", 5)]),
    (
        "What is the difference between GetComponent and TryGetComponent?",
        [("notes.pdf", 1)],
    ),
    (
        "Does Unity charge developers per installation of their game?",
        [("CSE-411 Lecture 0 Notes.pdf", 3)],
    ),
    (
        "Which folders should I leave out when zipping my project to submit it?",
        [("CSE-411 Lecture 1 Notes.pdf", 5), ("CSE-411 Lecture 1 Notes.pdf", 6)],
    ),
    (
        "Why does my object still move at the old speed after I changed the number in my script?",
        [("GD Lecture 2 Notes.pdf", 3), ("GD Lecture 2 Notes.pdf", 5)],
    ),
    (
        "What should I check if my MATLAB answer does not match my hand calculation for K?",
        [("Lecture09.pdf", 13)],
    ),
    (
        "Which MATLAB function should I use instead of place when eigenvalues are repeated?",
        [("Lecture08.pdf", 20)],
    ),
    (
        "Is it safe to use the question mark operator on a destroyed object?",
        [("notes.pdf", 4)],
    ),
    ("Why should GetComponent be cached in Awake?", [("notes.pdf", 1)]),
    # --- your questions ---
    ("What is the purpose of GetComponent?", [("notes.pdf", 1), ("notes.pdf", 4)]),
    ("What are the methods of referencing other objects?", [("notes.pdf", 2)]),
    ("Why is Destroy deferred?", [("notes.pdf", 3)]),
    ("When is a system unstable?", [("Lecture08.pdf", 3), ("Lecture09.pdf", 3)]),
    (
        "How many types of controllers are there?",
        [("Lecture08.pdf", 4), ("Lecture09.pdf", 4)],
    ),
    (
        "Which controller changes the system matrix from A to A-BK?",
        [("Lecture08.pdf", 5)],
    ),
    ("How does feedback move the eigenvalues of a system?", [("Lecture08.pdf", 5)]),
    (
        "How to compute the rank of a matrix?",
        [("Lecture08.pdf", 8), ("Lecture08.pdf", 9), ("Lecture08.pdf", 10)],
    ),
    (
        "How do I test whether a system is controllable?",
        [("Lecture08.pdf", 7), ("Lecture08.pdf", 15)],
    ),
    ("What is meant by desiredegn?", [("Lecture08.pdf", 20)]),
    (
        "How do I find the value of K for a state feedback controller?",
        [
            ("Lecture08.pdf", 16),
            ("Lecture08.pdf", 18),
            ("Lecture08.pdf", 19),
            ("Lecture08.pdf", 20),
            ("Lecture09.pdf", 2),
        ],
    ),
    # --- Unity, in a stuck student's words ---
    (
        "How much time does the computer have to draw one frame at 60 FPS?",
        [("CSE-411 Lecture 0 Notes.pdf", 1), ("CSE-411 Lecture 0 Notes.pdf", 7)],
    ),
    (
        "The Android option is greyed out in Unity, what do I do?",
        [("CSE-411 Lecture 0 Notes.pdf", 6)],
    ),
    (
        "When should I pick Unreal instead of Unity?",
        [("CSE-411 Lecture 0 Notes.pdf", 3), ("CSE-411 Lecture 0 Notes.pdf", 4)],
    ),
    (
        "Why don't I write a main loop in my Unity scripts?",
        [
            ("CSE-411 Lecture 0 Notes.pdf", 5),
            ("CSE-411 Lecture 0 Notes.pdf", 7),
            ("GD Lecture 2 Notes.pdf", 2),
        ],
    ),
    (
        "Why is my imported model bright pink?",
        [("CSE-411 Lecture 1 Notes.pdf", 4), ("CSE-411 Lecture 1 Notes.pdf", 5)],
    ),
    (
        "I lost all my edits after pressing stop, why?",
        [("CSE-411 Lecture 1 Notes.pdf", 2), ("CSE-411 Lecture 1 Notes.pdf", 5)],
    ),
    ("Why does moving the sun light do nothing?", [("CSE-411 Lecture 1 Notes.pdf", 4)]),
    (
        "Why does the position of a child object not match where it is in the scene?",
        [("CSE-411 Lecture 1 Notes.pdf", 3)],
    ),
    (
        "Why is moving diagonally faster than moving straight?",
        [("GD Lecture 2 Notes.pdf", 4), ("GD Lecture 2 Notes.pdf", 6)],
    ),
    (
        "Input.GetAxis throws an error when I run the game",
        [("GD Lecture 2 Notes.pdf", 5), ("GD Lecture 2 Notes.pdf", 6)],
    ),
    (
        "My character jumps again and again while I hold space",
        [("GD Lecture 2 Notes.pdf", 5), ("GD Lecture 2 Notes.pdf", 6)],
    ),
    (
        "Unity won't let me attach my script to an object",
        [("GD Lecture 2 Notes.pdf", 1), ("GD Lecture 2 Notes.pdf", 5)],
    ),
    ("What is Time.timeScale for?", [("GD Lecture 2 Notes.pdf", 3)]),
    (
        "Why can't I set transform.position.x directly?",
        [("notes.pdf", 3), ("notes.pdf", 4)],
    ),
    ("FindObjectOfType gives a warning, what replaces it?", [("notes.pdf", 2)]),
    ("How do I make sure a script always has a Rigidbody?", [("notes.pdf", 2)]),
    # --- Control systems ---
    ("What is rank(P) = n used for?", [("Lecture08.pdf", 7), ("Lecture09.pdf", 2)]),
    (
        "What mistakes do students make in the exam about controllability?",
        [("Lecture08.pdf", 11)],
    ),
    (
        "What K do I get for poles at -3 and -5?",
        [
            ("Lecture08.pdf", 19),
            ("Lecture08.pdf", 20),
            ("Lecture09.pdf", 5),
            ("Lecture09.pdf", 13),
        ],
    ),
    (
        "What are the steps to design a state feedback controller by hand?",
        [("Lecture09.pdf", 2)],
    ),
    ("What is the time constant of a first order system?", [("Lecture07.pdf", 2)]),
    ("What does natural frequency mean?", [("Lecture07.pdf", 6)]),
    (
        "What is the difference between overdamped and critically damped?",
        [("Lecture07.pdf", 9)],
    ),
    (
        "What do I need to know for the exam on second order systems?",
        [("Lecture07.pdf", 21)],
    ),
]
from hybrid import semantic_search, hybrid_search, rerank_search, chunk_info


def evaluate(search_fn):
    ranks = {}
    for question, answers in tests:
        rank = None
        for i, chunk_id in enumerate(search_fn(question, 10), start=1):
            info = chunk_info(chunk_id)
            if (info["source"], info["page"]) in answers:
                rank = i
                break
        ranks[question] = rank
    return ranks


def summary(ranks):
    top5 = sum(1 for r in ranks.values() if r is not None and r <= 5)
    score = sum(1 / r for r in ranks.values() if r is not None) / len(ranks)
    return top5, score


def show_changes(title, old, new):
    print(f"\n{title}")
    better = worse = 0
    for question, _ in tests:
        if old[question] != new[question]:
            print(f"  {old[question]} -> {new[question]} | {question}")
            o = old[question] if old[question] is not None else 999
            n = new[question] if new[question] is not None else 999
            if n < o:
                better += 1
            else:
                worse += 1
    print(f"  improved: {better} | got worse: {worse}")


sem = evaluate(semantic_search)
hyb = evaluate(hybrid_search)
rer = evaluate(rerank_search)

print()
for name, ranks in [("semantic", sem), ("hybrid", hyb), ("rerank", rer)]:
    top5, score = summary(ranks)
    print(f"{name:9} | top 5: {top5}/{len(tests)} | average rank score: {score:.2f}")

show_changes("Rank changed (semantic -> hybrid):", sem, hyb)
show_changes("Rank changed (hybrid -> hybrid + rerank):", hyb, rer)
