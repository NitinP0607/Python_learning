questions = [
    [
        "Which language is used to create Facebook?",
        "Python",
        "Java",
        "C++",
        "JavaScript",
        2
    ],
    [
        "Which keyword is used to define a function in Python?",
        "func",
        "define",
        "def",
        "function",
        3
    ],
    [
        "Which data type is immutable in Python?",
        "List",
        "Dictionary",
        "Set",
        "Tuple",
        4
    ],
    [
        "Who developed Python?",
        "Guido van Rossum",
        "James Gosling",
        "Dennis Ritchie",
        "Bjarne Stroustrup",
        1
    ]
]

levels = [1000, 2000, 3000, 5000]

money_won = 0

for i in range(len(questions)):
    question = questions[i]

    print("\n" + "=" * 40)
    print(f"Question for Rs. {levels[i]}")
    print(question[0])

    print(f"1. {question[1]}")
    print(f"2. {question[2]}")
    print(f"3. {question[3]}")
    print(f"4. {question[4]}")

    try:
        reply = int(input("Enter your answer (1-4): "))

        if reply == question[5]:
            print("✅ Correct Answer!")
            money_won += levels[i]
            print(f"You have won Rs. {money_won}")

        else:
            print("❌ Wrong Answer!")
            print(f"You won Rs. {money_won}")
            break

    except ValueError:
        print("Please enter a number between 1 and 4.")
        break

else:
    print("\n🎉 Congratulations!")
    print(f"You won Rs. {money_won}")