
questions = [
    {
        "question": "What is a strong password?",
        "options": [
            "A. 123456",
            "B. Your name",
            "C. A long, unique combination of characters",
            "D. password"
        ],
        "answer": "C"
    },
    {
        "question": "What is phishing?",
        "options": [
            "A. A computer upgrade",
            "B. An attempt to steal information using fake messages",
            "C. A programming language",
            "D. A backup method"
        ],
        "answer": "B"
    },
    {
        "question": "What does MFA stand for?",
        "options": [
            "A. Multi-Factor Authentication",
            "B. Multiple File Access",
            "C. Main Function Application",
            "D. Managed Firewall Access"
        ],
        "answer": "A"
    },
    {
        "question": "What should you do with a suspicious email link?",
        "options": [
            "A. Click immediately",
            "B. Forward it to everyone",
            "C. Enter your password",
            "D. Avoid clicking and verify the sender"
        ],
        "answer": "D"
    },
    {
        "question": "Why should software be updated?",
        "options": [
            "A. To remove all files",
            "B. To improve security and fix bugs",
            "C. To reduce RAM",
            "D. To disable the internet"
        ],
        "answer": "B"
    }
]

score = 0

print("\n===== DIGITAL SAFETY QUIZ =====")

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
