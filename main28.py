from textblob import TextBlob
from colorama import Fore, init
import random
import time

init(autoreset=True)

memory = {"name": "", "hobby": ""}

def get_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0.3:
        return "positive"
    elif polarity < -0.3:
        return "negative"
    else:
        return "neutral"

def emotion_reply(sentiment):
    replies = {
        "positive": ["That's awesome 😄", "Nice, keep it up!", "Sounds great!"],
        "negative": ["Oh... that doesn't sound good.", "Hope things improve.", "Stay strong 💪"],
        "neutral": ["Okay.", "Hmm alright.", "Got it."]
    }
    return random.choice(replies[sentiment])

def chatbot():
    print(Fore.CYAN + "🤖 Hello! What's your name?")
    memory["name"] = input("You: ").strip().capitalize()

    print(Fore.GREEN + f"Nice to meet you, {memory['name']}!")

    print(Fore.CYAN + "What are your hobbies?")
    memory["hobby"] = input("You: ").strip()

    print(Fore.GREEN + f"{memory['hobby']} sounds fun! 😎")

    while True:
        user = input(Fore.YELLOW + f"{memory['name']}: ")

        if user.lower() == "exit":
            print(Fore.RED + "Goodbye 👋")
            break

        sentiment = get_sentiment(user)
        emo = emotion_reply(sentiment)

        if "hobby" in user.lower():
            reply = f"You enjoy {memory['hobby']}!"
        elif "time" in user.lower():
            reply = f"Current time is {time.strftime('%H:%M:%S')}"
        elif "name" in user.lower():
            reply = f"You're {memory['name']}!"
        else:
            reply = random.choice([
                "Tell me more.",
                "Interesting...",
                f"Does {memory['hobby']} make you feel that way?",
                "Why do you think that?"
            ])

        print(Fore.MAGENTA + f"🤖 {emo} {reply}")

        again = input(Fore.CYAN + "Continue? (yes/no): ").lower()
        if again != "yes":
            print(Fore.RED + "Chat ended 👋")
            break

chatbot()