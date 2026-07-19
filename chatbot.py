import os
from datetime import datetime
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chatBot_response(message, name):
    responses = {
        "hello": f"Hi! {name}",
        "how are you?": "I'm fine, thanks!",
        "bye": "Goodbye!",
        "what is your name?": "My name is ChatBot",
        "thank you": "You're welcome!",
        "good morning": "Good morning!"
    }

    if message in responses:
        return responses[message]
    elif message == "time":
        return datetime.now().strftime("%H:%M:%S")
    elif message == "date":
        return datetime.now().strftime("%d:%m:%Y")
    elif message.startswith("add"):
        try:
            nums = message.split()
            return str(int(nums[1]) + int(nums[2]))
        except:
            return "Usage: add <num1> <num2>"
    elif message.startswith("subtract"):
        try:
            nums = message.split()
            return str(int(nums[1]) - int(nums[2]))
        except:
            return "Usage: subtract <num1> <num2>"
    elif message.startswith("multiply"):
        try:
            nums = message.split()
            return str(int(nums[1]) * int(nums[2]))
        except:
            return "Usage: multiply <num1> <num2>"
    elif message.startswith("divide"):
        try:
            nums = message.split()
            return str(int(nums[1]) / int(nums[2]))
        except ZeroDivisionError:
            return "Cannot divide by zero."
        except:
            return "Usage: divide <num1> <num2>"
    else:
        try:
            response = client.responses.create(
                model="gpt-5",
                input=message
            )
            return response.output_text
        except Exception as e:
            return f"Error: {e}"

count = 0
name = input("Enter your name: ")

while True:
    user_message = input("You: ").strip().lower()
    count += 1
    response = chatBot_response(user_message, name)
    print("Bot:", response)

    if user_message == "bye":
        print("Total messages:", count)
        break
