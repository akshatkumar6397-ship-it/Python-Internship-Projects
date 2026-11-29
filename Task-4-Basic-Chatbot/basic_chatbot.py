def chatbot(message):
    if message in ["hello", "hi", "hey"]:
        return "Hi! How can I help you?"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I am a Python chatbot."
    elif message == "thank you":
        return "You're welcome!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."


print("===== BASIC CHATBOT =====")
print("Type 'bye' to exit.\n")

while True:
    message = input("You: ").lower().strip()
    print("Bot:", chatbot(message))

    if message == "bye":
        break
