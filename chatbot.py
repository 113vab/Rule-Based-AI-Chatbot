print("=" * 40)
print("      Welcome to AI ChatBot")
print("=" * 40)
print("Type 'bye' to exit the chatbot.\n")

while True:

    user = input("You: ").lower().strip()

    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you today?")

    elif user == "good morning":
        print("Bot: Good Morning! Hope you have a great day.")

    elif user == "good evening":
        print("Bot: Good Evening!")

    elif user == "how are you":
        print("Bot: I am doing well. Thanks for asking!")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence. It helps machines perform tasks that usually require human intelligence.")

    elif user == "what is python":
        print("Bot: Python is a popular programming language used in web development, AI, data science, and automation.")

    elif user == "who made you":
        print("Bot: I was created by Vaibhav as part of a DecodeLabs project.")

    elif user == "help":
        print("Bot: You can ask me about AI, Python, greetings, or general questions.")

    elif user == "thank you" or user == "thanks":
        print("Bot: You're welcome!")

    elif user == "bye" or user == "exit":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that question.")