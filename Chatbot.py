# DecodeLabs AI Internship
# Project 1 - Rule-Based AI Chatbot
# Intern: Malaika Iman
# Batch:2026


from datetime import datetime

print("=" * 50)
print("       DECODE ASSISTANT v1.0")
print("=" * 50)

name = input("Hello! What is your name? ")

print(f"\nWelcome {name}!")
print("Type 'help' to see available commands.\n")

# Static responses -> dictionary (fast lookup, easy to expand)
responses = {
    "hi": "Bot: Hello! Nice to meet you.",
    "hello": "Bot: Hello! Nice to meet you.",
    "hey": "Bot: Hello! Nice to meet you.",
    "how are you": "Bot: I am doing great. Thanks for asking!",
    "what is ai": "Bot: AI stands for Artificial Intelligence.",
    "motivation": "Bot: Success is the sum of small efforts repeated every day.",
    "study tip": "Bot: Study for 25 minutes and take a 5-minute break.",
    "joke": "Bot: Why do programmers prefer dark mode? Because light attracts bugs!",
}

while True:

    user = input("You: ").lower().strip()

    # 1. Check the dictionary first (covers most commands)
    if user in responses:
        print(responses[user])

    # 2. Handle commands that NEED code logic (can't be a fixed string)
    elif user == "your name":
        print("Bot: I am Decode Assistant.")

    elif user == "who made you":
        print(f"Bot: I was created by {name} for DecodeLabs.")

    elif user == "date":
        today = datetime.now()
        print("Bot:", today.strftime("%d-%m-%Y"))

    elif user == "time":
        current_time = datetime.now()
        print("Bot:", current_time.strftime("%H:%M:%S"))

    elif user == "help":
        print("""
Available Commands:
hello
how are you
your name
what is ai
who made you
motivation
study tip
joke
date
time
help
bye
        """)

    elif user == "bye":
        print(f"Bot: Goodbye {name}! Have a wonderful day.")
        break

    else:
        print("Bot: Sorry, I don't understand that command.")