# Simple Rule-Based Chatbot

def chatbot():

    print("=== Welcome to Basic Chatbot ===")
    print("Type 'bye' to stop the chatbot.\n")

    while True:

        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "what is your name":
            print("Bot: My name is Basic Chatbot.")

        elif user == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

# Calling function
chatbot()