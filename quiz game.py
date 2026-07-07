questions = ("How many elements are there in the Periodic table?",
             "What is the most abundant gas in the world?",
             "Which bird has the largest egg?",
             "How many bones are in the human body?",
             "Which is the hottest planet in the solar system?")

options = (("A. 116", "B. 118", "C. 110", "D. 34"),
           ("A. Oxygen", "B. Argon", "C. CO2", "D. Nitrogen"),
           ("A. Eagle", "B. Ostrich", "C. Parrot", "D. Emu"),
           ("A. 124", "B. 390", "C. 206", "D. 177"),
           ("A. Neptune", "B. Earth", "C. Venus", "D. Jupiter"))

answers = ("B", "D", "B", "C", "C")
guesses = []
score = 0
question_number = 0

for question in questions:
    print("-----------------------------")
    print(question)
    for option in options[question_number]:
        print(option)

    guess = input("Enter A, B, C, or D: ").upper()  # ✅ Moved outside inner loop
    guesses.append(guess)

    if guess == answers[question_number]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT")
        print(f"{answers[question_number]} is the correct answer")

    question_number += 1  # ✅ Moved outside inner loop

print("=============================")
print(f"Your score: {score}/{len(questions)}")
print(f"Your answers: {guesses}")
print(f"Correct answers: {list(answers)}")