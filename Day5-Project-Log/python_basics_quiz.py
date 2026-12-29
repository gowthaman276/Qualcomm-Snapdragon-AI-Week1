
questions = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. create", "D. fun"],
        "answer": "B"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. int", "B. str", "C. bool", "D. list"],
        "answer": "C"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. #", "B. //", "C. <!--", "D. **"],
        "answer": "A"
    },
    {
        "question": "What is the output of print(2 + 3)?",
        "options": ["A. 23", "B. 6", "C. Error", "D. 5"],
        "answer": "D"
    },
    {
        "question": "Which data structure stores multiple items in an ordered collection?",
        "options": ["A. int", "B. list", "C. bool", "D. float"],
        "answer": "B"
    }
]

score = 0

print("\n===== PYTHON BASICS QUIZ =====")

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
