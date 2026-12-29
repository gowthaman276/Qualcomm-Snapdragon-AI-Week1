
questions = [
    {
        "question": "What is the brain of a computer?",
        "options": ["A. RAM", "B. CPU", "C. Hard Disk", "D. Monitor"],
        "answer": "B"
    },
    {
        "question": "Which component stores data temporarily?",
        "options": ["A. RAM", "B. ROM", "C. SSD", "D. Keyboard"],
        "answer": "A"
    },
    {
        "question": "Which one is an output device?",
        "options": ["A. Mouse", "B. Keyboard", "C. Monitor", "D. Scanner"],
        "answer": "C"
    },
    {
        "question": "Which is an example of secondary storage?",
        "options": ["A. RAM", "B. CPU", "C. Cache", "D. SSD"],
        "answer": "D"
    },
    {
        "question": "What is the main function of an operating system?",
        "options": [
            "A. Manage computer hardware and software",
            "B. Print documents only",
            "C. Browse websites only",
            "D. Store electricity"
        ],
        "answer": "A"
    }
]

score = 0

print("\n===== COMPUTER BASICS QUIZ =====")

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
