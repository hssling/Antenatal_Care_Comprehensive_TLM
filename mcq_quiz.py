#!/usr/bin/env python3
"""
MCQ Quiz for Antenatal Care (ANC) and SDG
"""

questions = [
    {
        "question": "What is the primary purpose of Antenatal Care (ANC)?",
        "options": ["A) To treat existing diseases", "B) To monitor pregnancy and ensure healthy outcomes", "C) To perform surgeries", "D) To provide postnatal care"],
        "answer": "B"
    },
    {
        "question": "According to WHO, what is the minimum number of ANC contacts recommended?",
        "options": ["A) 4", "B) 6", "C) 8", "D) 10"],
        "answer": "C"
    },
    {
        "question": "Which SDG target directly relates to reducing maternal mortality?",
        "options": ["A) 3.1", "B) 3.2", "C) 3.7", "D) 3.8"],
        "answer": "A"
    },
    {
        "question": "In India, ANC services are primarily provided under which program?",
        "options": ["A) Ayushman Bharat", "B) National Health Mission", "C) Swachh Bharat", "D) Digital India"],
        "answer": "B"
    },
    {
        "question": "What is a major challenge in ANC delivery?",
        "options": ["A) Over-accessibility", "B) Rural-urban disparities", "C) Too many providers", "D) Excessive funding"],
        "answer": "B"
    }
]

def run_quiz():
    score = 0
    total = len(questions)

    print("ANC and SDG MCQ Quiz")
    print("=" * 30)

    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}: {q['question']}")
        for option in q['options']:
            print(option)

        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer == q['answer']:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer is {q['answer']}")

    print(f"\nQuiz Complete! Your score: {score}/{total}")
    percentage = (score / total) * 100
    print(f"Percentage: {percentage:.1f}%")

    if percentage >= 80:
        print("Excellent! You have a good understanding of ANC and SDG.")
    elif percentage >= 60:
        print("Good job! Review the material for better understanding.")
    else:
        print("You may need to study more. Refer to the chapters.")

if __name__ == "__main__":
    run_quiz()