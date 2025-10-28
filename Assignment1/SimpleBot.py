import random
import datetime

def simple_chatbot():
    """
    An enhanced rule-based chatbot agent.
    It perceives user input and responds using keyword-based rules.
    """
    print("AI-Chatbot: Hello! I’m your friendly chatbot 🤖")
    print("AI-Chatbot: You can talk to me about 'hello', 'name', 'weather', 'time', 'joke', or say 'bye' to exit.\n")

    while True:
        user_input = input("You: ").strip().lower()

        # Greetings
        if any(greet in user_input for greet in ["hello", "hi", "hey"]):
            responses = [
                "Hello there! 👋",
                "Hey! How are you today?",
                "Hi! Nice to see you again."
            ]
            print("AI-Chatbot:", random.choice(responses))

        # Asking name
        elif "your name" in user_input:
            print("AI-Chatbot: I’m ChatBot-101 — your simple AI companion.")

        # Asking how chatbot is
        elif "how are you" in user_input:
            responses = [
                "I'm functioning perfectly, thanks for asking!",
                "I’m great — 0 bugs today 😄",
                "Just another beautiful day in the code world!"
            ]
            print("AI-Chatbot:", random.choice(responses))

        # Asking for time
        elif "time" in user_input:
            now = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"AI-Chatbot: The current time is {now}")

        # Weather query
        elif "weather" in user_input:
            responses = [
                "It’s always sunny in my virtual world!",
                "I can't check the weather, but I hope it's nice where you are!",
                "No clouds in sight — only clean code!"
            ]
            print("AI-Chatbot:", random.choice(responses))

        # Telling a joke
        elif "joke" in user_input:
            jokes = [
                "Why do programmers prefer dark mode? Because light attracts bugs! 😂",
                "Why was the computer cold? It left its Windows open! ❄️",
                "I would tell you a UDP joke, but you might not get it."
            ]
            print("AI-Chatbot:", random.choice(jokes))

        # Responding to thanks
        elif "thank" in user_input:
            responses = [
                "You're very welcome!",
                "No problem at all 😊",
                "Glad I could help!"
            ]
            print("AI-Chatbot:", random.choice(responses))

        # Exit condition
        elif any(word in user_input for word in ["bye", "exit", "quit"]):
            print("AI-Chatbot: Goodbye! Have a fantastic day 🌟")
            break

        # Unknown inputs
        else:
            responses = [
                "Hmm... I’m not sure how to respond to that 🤔",
                "Interesting! But I don’t quite understand.",
                "Could you rephrase that for me?"
            ]
            print("AI-Chatbot:", random.choice(responses))

# Run chatbot
if __name__ == "__main__":
    simple_chatbot()
