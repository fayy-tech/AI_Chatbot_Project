print("Hello! I am the AI Course Assistant Bot.")
print("You can ask me questions about AI or the university.")
print("Type 'exit' to stop the chatbot.\n")

while True:

    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Goodbye! Have a great day.")
        break

    elif "hello" in user_input or "hi" in user_input:
        print("Bot: Hello! How can I help you today?")

    elif "ai" in user_input:
        print("Bot: Artificial Intelligence (AI) is the simulation of human intelligence by machines.")

    elif "course" in user_input:
        print("Bot: The AI programming course teaches Python, machine learning basics, and AI applications.")

    elif "university" in user_input:
        print("Bot: Our university offers several technology programs including AI and Cybersecurity.")

    elif "python" in user_input:
        print("Bot: Python is a popular programming language used in AI development.")

    elif "thank" in user_input:
        print("Bot: You're welcome! I'm happy to help.")

    else:
        print("Bot: Sorry, I don't understand that yet. Please ask another question.")