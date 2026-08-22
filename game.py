import random
import requests
import html

print("🇮🇳 Welcome to Indian Quiz Game 🇮🇳")


# Your Indian questions
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "New Delhi", "Kolkata", "Chennai"],
        "answer": "New Delhi"
    },
    {
        "question": "What is the national animal of India?",
        "options": ["Lion", "Elephant", "Tiger", "Leopard"],
        "answer": "Tiger"
    },
    {
        "question": "What is the national bird of India?",
        "options": ["Parrot", "Peacock", "Eagle", "Sparrow"],
        "answer": "Peacock"
    },
    {
        "question": "Which is the national flower of India?",
        "options": ["Rose", "Lotus", "Sunflower", "Lily"],
        "answer": "Lotus"
    },
    {
        "question": "Which festival is known as the Festival of Lights?",
        "options": ["Holi", "Diwali", "Eid", "Christmas"],
        "answer": "Diwali"
    }
]


# API URL for easy multiple-choice questions
url = "https://opentdb.com/api.php?amount=5&difficulty=easy&type=multiple"


try:
    response = requests.get(url)
    data = response.json()

    # Add API questions
    for item in data["results"]:

        question = html.unescape(item["question"])
        correct_answer = html.unescape(item["correct_answer"])

        options = item["incorrect_answers"].copy()
        options.append(item["correct_answer"])

        options = [
            html.unescape(option)
            for option in options
        ]

        questions.append({
            "question": question,
            "options": options,
            "answer": correct_answer
        })

except:
    print("⚠️ API could not load. Using Indian questions only.")


# Shuffle all questions
random.shuffle(questions)

score = 0


# Ask 5 questions
for data in questions[:5]:

    print("\n" + "=" * 40)
    print("Question:", data["question"])

    options = data["options"].copy()
    random.shuffle(options)

    # Display options
    for i in range(4):
        print(f"{i + 1}. {options[i]}")

    # Input validation
    while True:

        answer = input("Enter your answer (1-4): ")

        if answer in ["1", "2", "3", "4"]:
            break

        print("❌ Please enter a number from 1 to 4.")

    selected_answer = options[int(answer) - 1]

    # Check answer
    if selected_answer == data["answer"]:

        print("✅ Correct!")
        score += 1

    else:

        print("❌ Wrong!")
        print("Correct answer:", data["answer"])


# Final result
print("\n" + "=" * 40)
print("🇮🇳 GAME OVER 🇮🇳")
print("Your Score:", score, "/ 5")


if score == 5:
    print("🏆 Excellent! Perfect Score!")
elif score >= 3:
    print("👏 Good Job!")
else:
    print("📚 Keep practicing!")