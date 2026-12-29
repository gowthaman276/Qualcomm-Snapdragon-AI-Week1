
questions = [
    {
        "question": "Which command displays the current directory in PowerShell?",
        "options": ["A. pwd", "B. mkdir", "C. clear", "D. python"],
        "answer": "A"
    },
    {
        "question": "Which command lists files and folders?",
        "options": ["A. cd", "B. ls", "C. mkdir", "D. exit"],
        "answer": "B"
    },
    {
        "question": "Which command creates a new directory?",
        "options": ["A. pwd", "B. cd", "C. mkdir", "D. git push"],
        "answer": "C"
    },
    {
        "question": "What does git status show?",
        "options": [
            "A. Computer temperature",
            "B. Python version",
            "C. Internet speed",
            "D. Current repository changes"
        ],
        "answer": "D"
    },
    {
        "question": "Which command sends committed changes to a remote repository?",
        "options": [
            "A. git push",
            "B. git status",
            "C. git init",
            "D. git log"
        ],
        "answer": "A"
    }
]

score = 0

print("\n===== COMMAND LINE BASICS QUIZ =====")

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
