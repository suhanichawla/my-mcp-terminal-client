import anthropic
import os
import httpx
import ssl
from dotenv import load_dotenv

# Set your API key as an environment variable
# export ANTHROPIC_API_KEY='your-api-key-here'
load_dotenv()

# Create SSL context that handles certificate issues
ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

# Create client with SSL configuration that handles corporate firewalls
client = anthropic.Anthropic(
    http_client=httpx.Client(
        verify=ssl_context,  # Use custom SSL context
        timeout=30.0
    )
)

message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "What is the capital of France?"}
    ]
)

print(message.content[0].text)
