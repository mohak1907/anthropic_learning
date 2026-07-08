from dotenv import load_dotenv
# store the Anthropic API key in .env file under ANTHROPIC_API_KEY="" before running this code.
load_dotenv()

from anthropic import Anthropic

client = Anthropic()
model = "claude-sonnet-4-6"

# Start with an empty message list
messages = []

def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
    )
    return message.content[0].text # only sending first content block's text


while True:
    try:
        # get user input
        user_input = input("> ")
        print(">", user_input)

        # add user input to list of messages
        add_user_message(messages, user_input)

        # call claude with the 'chat' function
        answer = chat(messages)

        # add generate text to the list of messages
        add_assistant_message(messages, answer)

        # Print generate text
        print("---")
        print(answer)
        print("---")
    except KeyboardInterrupt:
        print("Exited by user")

