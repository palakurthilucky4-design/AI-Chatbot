from chatbot import get_response

print("=" * 50)
print("        RULE-BASED AI CHATBOT")
print("=" * 50)
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

while True:

    user_input = input("You : ")

    response = get_response(user_input)

    print("Bot :", response)

    if user_input.lower().strip() == "bye":
        break