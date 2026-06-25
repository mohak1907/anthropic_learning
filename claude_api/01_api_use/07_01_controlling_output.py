'''
When you need Claude to generate structured data like JSON, Python code, or bulleted lists,
you'll often run into a common problem:Claude wants to be helpful and add explanatory text around your content.
While this is usually great, sometimes you need just the raw data with nothing else.

This technique isn't limited to JSON generation. Use it anytime you need structured data without commentary:

Python code snippets
Bulleted lists
CSV data
Any formatted content where you want just the content, not explanations
'''

from dotenv import load_dotenv
# store the Anthropic API key in .env file under ANTHROPIC_API_KEY="" before running this code.
load_dotenv()

from anthropic import Anthropic
from typing import List
import json

client = Anthropic()
model = "claude-sonnet-4-6"


def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages, stop_sequences: List[str]):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
        stop_sequences=stop_sequences
    )
    return message.content[0].text


# Start with an empty message list
messages = []

prompt = "Generate a very short event bridge rule as json"

add_user_message(messages, prompt)

add_assistant_message(messages, "```json") # defining the Header of the data to extract

text = chat(messages, stop_sequences=["```"]) # stop sequence tells the footer of the data to extract

# Clean up and parse the JSON
clean_json = json.loads(text.strip())
# pretty print JSON
print(json.dumps(clean_json, indent=2))