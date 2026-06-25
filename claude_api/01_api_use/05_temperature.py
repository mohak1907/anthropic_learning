"""
Temperature is a powerful parameter that controls how predictable or creative Claude's responses will be.
Understanding how to use it effectively can dramatically improve your AI applications.

Temperature is a decimal value between 0 and 1 that directly influences these selection probabilities.
It's like adjusting the "creativity dial" on Claude's responses.
At low temperatures (near 0), Claude becomes very deterministic - it almost always picks the highest probability token.
At high temperatures (near 1), Claude distributes probability more evenly across options, leading to more varied and creative outputs.
"""
from dotenv import load_dotenv
# store the Anthropic API key in .env file under ANTHROPIC_API_KEY="" before running this code.
load_dotenv()

from anthropic import Anthropic
from typing import Optional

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

def chat(messages: list, system_prompt: Optional[str] = None, temperature=1.0):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature
    }
    if system_prompt:
        params["system"] = system_prompt
    message = client.messages.create(**params)
    return message.content[0].text


system_prompt = """
You are a patient match tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
"""
message = input("Enter the prompt:-\n> ")
add_user_message(messages, message)
temperature = float(input("Enter the model temperature b/w 0-1:-\n> "))
answer = chat(messages, system_prompt, temperature)
print(answer)