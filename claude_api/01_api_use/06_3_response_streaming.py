'''
When building chat applications with Claude, there's a significant user experience challenge:
responses can take 10-30 seconds to generate, leaving users staring at a loading spinner.
The solution is response streaming, which lets users see text appear chunk by chunk as Claude generates it,
creating a much more responsive feel.
'''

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

def streaming_chat_raw(messages: list, system_prompt: Optional[str] = None, temperature=0.5):
    '''
    We just have to provide stream=True
    Here we have to manually detect the event type and read ContentBlockDelta type to get response strings.
    Better way is to use SDK's inbuilt method for streaming.
    '''
    stream = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
        temperature=temperature,
        stream=True
    )

    for event in stream:
        print(event)

def streaming_chat_inbuilt(messages: list, system_prompt: Optional[str] = None, temperature=0.5):
    '''
    uses iterator to stream the text directly, without explicitly using methods like RawMessageDeltaEvent to detect the event types before extracting texts.
    '''
    with client.messages.stream(
        model=model,
        max_tokens=1000,
        messages=messages,
        temperature=temperature,
    ) as stream:
        for text in stream.text_stream:
            # Send each chunk to your client
            print(text, end="")

    # Get the complete message for database storage
    final_message = stream.get_final_message()
    print(final_message)