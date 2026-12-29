
questions = [
    {
        "question": "What is Visual Studio Code?",
        "options": [
            "A. An operating system",
            "B. A code editor",
            "C. A database",
            "D. A web browser"
        ],
        "answer": "B"
    },
    {
        "question": "Which command checks the installed Python version?",
        "options": [
            "A. python --version",
            "B. python --delete",
            "C. python --remove",
            "D. python --stop"
        ],
        "answer": "A"
    },
    {
        "question": "What is a Python interpreter?",
        "options": [
            "A. A storage device",
            "B. A text editor",
            "C. A program that executes Python code",
            "D. A network cable"
        ],
        "answer": "C"
    },
    {
        "question": "Which action is safest before running an unfamiliar script?",
        "options": [
            "A. Run it as administrator immediately",
            "B. Delete your project",
            "C. Ignore its contents",
            "D. Inspect the code first"
        ],
        "answer": "D"
    },
    {
        "question": "What is the purpose of a code editor?",
        "options": [
            "A. Edit and manage source code",
            "B. Manufacture hardware",
            "C. Increase internet speed",
            "D. Replace the CPU"
        ],
        "answer": "A"
    }
]

score = 0

print("\n===== TOOLS AND LAB SAFETY QUIZ =====")

for i, q in enumerate(questions, start=1):
    print(f"\nQ{i}. {q['question']}")

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (A/B/C/D): ").strip().upper()

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect! Correct answer:", q["answer"])

print("\n===== QUIZ RESULT =====")
print("Your Score:", score, "/", len(questions))
print("Percentage:", (score / len(questions)) * 100, "%")
