from chatbot import basic_chatbot_response

def healthcare_chatbot_response(user_input):
    greetings = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]
    user_input = user_input.lower()

    if any(greet in user_input for greet in greetings):
        return "Hello! Welcome to the healthcare chatbot. How can I assist you with your health today?"
    else:
        return basic_chatbot_response(user_input)

def main():
    print("Chatbot script is running...")
    print("Healthcare Chatbot (type 'exit' to quit)")

    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        
        response = healthcare_chatbot_response(user_input)
        print("⚠️ This chatbot is for educational purposes only.")
        print("⚠️ Consult a doctor for medical advice.\n")
        print(f"Bot: {response}")

if __name__ == "__main__":
    main()