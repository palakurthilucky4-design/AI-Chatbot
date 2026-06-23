from responses import responses
from datetime import datetime

def get_response(user_input):

    user_input = user_input.lower().strip()

    if user_input == "time":
        return "Current Time: " + datetime.now().strftime("%I:%M %p")

    elif user_input == "date":
        return "Today's Date: " + datetime.now().strftime("%d-%m-%Y")

    elif user_input in responses:
        return responses[user_input]

    else:
        return "Sorry, I don't understand. Type 'help' to know what I can answer."