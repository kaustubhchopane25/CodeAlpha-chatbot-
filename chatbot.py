# Function for chatbot response
def chatbot_response(user_input):
    
    user_input = user_input.lower()

    if user_input == "hello" or user_input == "hi":
        return "Hi!"

    elif user_input == "how are you":
        return "I'm fine, thanks!"

    elif user_input == "what is your name":
        return "I am a simple Python chatbot."
    
    elif user_input == "what can you do":
        return "I can have a conversation with you!"
    
    elif user_input == "how old are you":
        return "I am just a few seconds old!"

    elif user_input == "bye":
        return "Goodbye!"
    
    elif  user_input == "who invented you":
        return "Mr Kaustubh Vijay Chopane "
     
    else:
        return "Sorry, I don't understand that."


# Main chatbot loop
print("Simple Chatbot")
print("Type 'bye' to exit")

while True:
    
    user_input = input("You: ")
    
    response = chatbot_response(user_input)
    
    print("Bot:", response)

    if user_input.lower() == "bye":
        break
print("Thank you for chatting!")