import random
import string
from datetime import datetime
tasks = []
print("=" * 60)
print(" Welcome to Spark AI Chatbot")
print("Type 'help' to see available commands")
print("Type 'exit' to quit")
print("=" * 60)

name = input("Enter your name: ").strip().title()

quotes = [
    "Success is the sum of small efforts repeated daily.",
    "Don't stop until you're proud.",
    "Dream big. Start small. Act now.",
    "Hard work beats talent when talent doesn't work hard."
]

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did Python go to school? To improve its class.",
    "Why was the computer cold? It left its Windows open."
]

facts = [
    "Honey never spoils.",
    "Octopuses have three hearts.",
    "The human brain contains about 86 billion neurons.",
    "Bananas are berries, but strawberries are not.",
    "A day on Venus is longer than a year on Venus."
]

while True:
    user = input(f"\n{name}: ").lower().strip()
    if user in ["hi", "hello", "hey"]:
        print(f"Spark AI: Hello {name}! ")

    elif user == "good morning":
        print(f"Spark AI: Good Morning, {name}!")
        print("Spark AI: Hope you have a productive day ahead!")

    elif user == "good afternoon":
        print(f"Spark AI: Good Afternoon, {name}! ")

    elif user == "good evening":
        print(f"Spark AI: Good Evening, {name}! ")

    elif user == "good night":
        print(f"Spark AI: Good Night, {name}! ")
        print("Spark AI: Sweet dreams and take care!")

    elif user == "who are you":
        print("Spark AI: I am your personal Student Assistant Chatbot.")

    elif user == "how are you":
        print("Spark AI: I am doing great and ready to help you!")

    elif user == "thank you":
        print("Spark AI: You're welcome!")

    elif user == "bye":
        print(f"Spark AI: Goodbye {name}! ")

    elif user == "time":
        print("Spark AI:", datetime.now().strftime("%H:%M:%S"))

    elif user == "date":
        print("Spark AI:", datetime.now().strftime("%d-%m-%Y"))

    elif user == "day":
        print("Spark AI:", datetime.now().strftime("%A"))

    elif user == "motivate me":
        print("Spark AI:", random.choice(quotes))

    elif user == "exam motivation":
        print("Spark AI: Every chapter you study today is one step closer to success!")

    elif user == "study tips":
        print("""  Study Tips
1. Study for 25 minutes.
2. Take a 5-minute break.
3. Revise before sleeping.
4. Practice previous year papers.
5. Stay consistent.
6. Avoid distractions.""")

    elif user == "joke":
        print("Spark AI:", random.choice(jokes))

    elif user == "ai fact":
        print("Spark AI: AI stands for Artificial Intelligence.")

    elif user == "fact":
        print("Spark AI:", random.choice(facts))

    elif user == "weather":
        print("Spark AI: I cannot access live weather, but you can check your weather app.")

    elif user == "favorite subject":
        subject = input("Enter your favorite subject: ")
        print(f"Spark AI: Wow! {subject} is an interesting subject.")

    elif user == "calculator":
        try:
            num1 = float(input("Enter first number: "))
            op = input("Enter operator (+ - * /): ")
            num2 = float(input("Enter second number: "))
            if op == "+":
                print("Result =", num1 + num2)
            elif op == "-":
                print("Result =", num1 - num2)
            elif op == "*":
                print("Result =", num1 * num2)
            elif op == "/":
                if num2 != 0:
                    print("Result =", num1 / num2)
                else:
                    print("Cannot divide by zero")
            else:
                print("Invalid operator")
        except:
            print("Invalid input")

    elif user == "percentage":
        try:
            obtained = float(input("Enter obtained marks: "))
            total = float(input("Enter total marks: "))
            percentage = (obtained / total) * 100
            print("Percentage =", round(percentage, 2), "%")
        except:
            print("Invalid input")

    elif user == "password":
        password = ""
        chars = string.ascii_letters + string.digits
        for i in range(8):
            password += random.choice(chars)
        print("Generated Password:", password)

    elif user == "guess":
        number = random.randint(1, 10)
        try:
            guess = int(input("Guess a number between 1 and 10: "))
            if guess == number:
                print(" Correct! You won.")
            else:
                print(" Wrong! The number was", number)
        except:
            print("Invalid input")

    elif user == "game":
        choices = ["rock", "paper", "scissors"]
        player = input("Choose rock, paper or scissors: ").lower()
        bot = random.choice(choices)
        print("Spark AI chose:", bot)
        if player == bot:
            print("It's a Draw!")
        elif (player == "rock" and bot == "scissors") or \
             (player == "paper" and bot == "rock") or \
             (player == "scissors" and bot == "paper"):
            print(" You Win!")
        else:
            print("Spark AI Wins!")

    # To-Do List
    elif user == "add task":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added successfully!")
    elif user == "show tasks":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\n Your Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif user == "help":
        print("""  AVAILABLE COMMANDS
Greetings:
hi
hello
hey
good morning
good afternoon
good evening
good night

Chat:
who are you
how are you
thank you
bye

Date & Time:
date
time
day

 Learning:
study tips
motivate me
exam motivation
ai fact
fact

 Utilities:
calculator
percentage
password

 Fun:
joke
guess
game

Tasks:
add task
show tasks

Others:
weather

 System:
help
exit""")

    elif user == "exit":
        print(f"Spark AI: Thank you for using me, {name}! ")
        break
    else:
        print("Spark AI: Sorry, I don't understand that command.")
        print("Spark AI: Type 'help' to see available commands.")