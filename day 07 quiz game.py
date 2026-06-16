quiz = {
    "What is the capital of India?"       : "delhi",
    "How many days in a leap year?"       : "366",
    "What language are we learning?"      : "python",
    "Which planet is closest to the sun?" : "mercury",
    "What is 12 x 12?"                    : "144"
}

player = input("Enter your name: ")
print(f"\nWelcome, {player}!")
print(f"You will be asked {len(quiz)} questions.")
print("=" * 35)

score = 0
wrong_questions = []
q_number = 1

for question, correct in quiz.items():
    print(f"\nQ{q_number}: {question}")
    answer = input("Your answer: ").lower().strip()

    if answer == correct:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Answer was: {correct.title()}")
        wrong_questions.append(question)
    q_number += 1

total = len(quiz)
percentage = (score / total) * 100

if percentage >= 80:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 40:
    grade = "C"
else:
    grade = "F - Keep practising!"

print(f"""
===== RESULTS =====
Player : {player}
Score  : {score} / {total}
Percent: {percentage}%
Grade  : {grade}
==================""")

if wrong_questions:
    print("\nReview these questions:")
    for q in wrong_questions:
        print(f" {q}")
else:
    print("\nPerfect score! No questions to review.")