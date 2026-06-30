print("==============================")
print("Welcome to AI Chatbot :")
print("==============================")
print("Type 'bye' to exit.\n")

while True:

    user = input("You: ").lower()

    if user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    elif user == "hello":
        print("Bot: Hi! How can I help you?")

    elif user == "hi":
        print("Bot: Hello!")
    
    elif user == "good morning":
        print("Bot: Good Morning! Have a wonderful day.")

    elif user == "good afternoon":
        print("Bot: Good Afternoon!")

    elif user == "good evening":
        print("Bot: Good Evening!")

    elif user == "who are you":
        print("Bot: I am a Rule-Based AI Chatbot developed by Shubham Singh Rajput.")

    elif user == "help":
        print("Bot: You can ask me about Python, Machine Learning, or say hello.")

    elif user == "how are you":
        print("Bot: I am fine. Thanks for asking!")

    elif user == "your name":
        print("Bot: I am an AI Chatbot.")

    elif user == "who created you":
        print("Bot: I was created by Shubham Singh Rajput.")

    elif user == "what is machine learning":
        print("Bot: Machine Learning enables computers to learn from data.")

    elif user == "what is python":
        print("Bot: Python is a popular programming language.")

    elif user == "thank you" or user == "thanks":
        print("Bot: You're welcome!")
    
    elif user == "":
        print("Bot: Please type something.")

    else:
        print("Bot: Sorry, I don't understand.")