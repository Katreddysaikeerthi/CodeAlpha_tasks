def chatbot():
    print("🤖 Hello! I'm AlphaBot — your friendly chatbot.")
    print("Type 'bye' anytime to exit")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["hello", "hi", "hey"]:
            print("AlphaBot: Hi there! Nice to meet you!")

        elif user_input in ["how are you", "how are you doing"]:
            print("AlphaBot: I'm doing great! Thanks for asking.")

        elif user_input in ["i am fine", "i'm fine", "good", "great"]:
            print("AlphaBot: That's awesome to hear!")

        elif user_input in ["what is your name", "who are you"]:
            print("AlphaBot: I'm AlphaBot, a simple chatbot created using Python!")

        elif user_input in ["bye", "exit", "quit"]:
            print("AlphaBot: Goodbye! Have a wonderful day!")
            break

        elif user_input == "":
            print("AlphaBot: Don't be shy, say something!")

        else:
            print("AlphaBot: I'm still learning. I didn't understand that.")

chatbot()