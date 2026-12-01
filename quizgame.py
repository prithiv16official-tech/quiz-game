questions = (
    "1. What is the capital of India?",
    "2. Which planet is known as the Red Planet?",
    "3. How many days are there in a week?",
    "4. Which language is used for web development?",
    "5. Who developed Python?"
)

options = (
    ("A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"),
    ("A. Earth", "B. Mars", "C. Jupiter", "D. Venus"),
    ("A. 5", "B. 6", "C. 7", "D. 8"),
    ("A. HTML", "B. Python", "C. Java", "D. All of the above"),
    ("A. Elon Musk", "B. Bill Gates", "C. Guido van Rossum", "D. Mark Zuckerberg")
)

answers = ("B", "B", "C", "D", "C")

guesses = []
score = 0

for question in questions:
    print("\n" + question)

    question_index = questions.index(question)

    for option in options[question_index]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)

    if guess == answers[question_index]:
        print("CORRECT!")
        score += 1
    else:
        print("WRONG!")

print("\n--------------------")
print("RESULTS")
print("--------------------")

print("Answers:", end=" ")
for answer in answers:
    print(answer, end=" ")

print("\nGuesses :", end=" ")
for guess in guesses:
    print(guess, end=" ")

score = int(score / len(questions) * 100)

print(f"\nYour score is: {score}%")