print("Welcome to AI Chatbot!")

name = input("Please enter your name: ")

print("Chatbot: Hello", name, "! How can I help you?")

def chatbot_response(message):
    message = message.lower()

    if message in ["hi", "hello", "hey"]:
        return "Hello! How are you?"

    elif "how are you" in message:
        return "I am fine! How can I help you?"

    elif "your name" in message:
        return "I am your Python Chatbot."

    elif "thank" in message:
        return "You're welcome!"

    elif "bye" in message:
        return "Goodbye! Have a nice day!"

while True:
    user_message = input("You: ")
    response = chatbot_response(user_message)
    print("Chatbot:", response)