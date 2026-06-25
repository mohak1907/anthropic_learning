from dotenv import load_dotenv
# store the Anthropic API key in .env file under ANTHROPIC_API_KEY="" before running this code.
load_dotenv()

from anthropic import Anthropic

client = Anthropic()
model = "claude-sonnet-4-6"

'''
we now create the message to be sent to claude.
define model to use,
set max token to use(input + output)
define role: either "user" or "assistant"
content: the actual text input.
'''
message = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "What is quantum computing? Answer in one sentence"
        }
    ]
)

print(message)

print(message.content[0].text)