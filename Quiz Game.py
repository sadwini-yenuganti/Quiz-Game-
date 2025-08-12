def run_quiz(questions):
    score = 0
    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)
        answer = input("Enter your answer (A/B/C/D): ").strip().upper()
        if answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f" Wrong! The correct answer was {q['answer']}")
    print(f"\nYour final score: {score}/{len(questions)}")

if __name__ == "__main__":
    quiz_questions = [
        {
            "question": "1. Which programming language is known as the language of the web?",
            "options": ["A. Python", "B. Java", "C. JavaScript", "D. C++"],
            "answer": "C"
        },
        {
            "question": "2. What does 'HTTP' stand for?",
            "options": ["A. HyperText Transfer Protocol", "B. HighText Transfer Protocol",
                        "C. HyperText Translate Program", "D. Hyper Transfer Text Protocol"],
            "answer": "A"
        },
        {
            "question": "3. Which keyword is used to define a function in Python?",
            "options": ["A. func", "B. def", "C. function", "D. define"],
            "answer": "B"
        }
    ]

    print(" Welcome to the Quiz Game!")
    run_quiz(quiz_questions)


EXPECTED OUTPUT
elcome to the Quiz Game!

1. Which programming language is known as the language of the web?
A. Python
B. Java
C. JavaScript
D. C++
Enter your answer (A/B/C/D): C
Correct!

2. What does 'HTTP' stand for?
A. HyperText Transfer Protocol
B. HighText Transfer Protocol
C. HyperText Translate Program
D. Hyper Transfer Text Protocol
Enter your answer (A/B/C/D): B
 Wrong! The correct answer was A

3. Which keyword is used to define a function in Python?
A. func
B. def
C. function
D. define
Enter your answer (A/B/C/D): B
 Correct!

Your final score: 2/3
