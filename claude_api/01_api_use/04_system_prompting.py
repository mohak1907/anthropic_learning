"""
Instead of getting generic answers, you can shape Claude's tone, style, and approach to match your specific use case.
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

def chat(messages: list, system_prompt: Optional[str] = None):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages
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

add_user_message(messages, "How do i solve 5x+3=2 for x?")
answer = chat(messages, system_prompt)
print(answer)