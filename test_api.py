import os
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment
api_key = os.getenv('ANTHROPIC_API_KEY')

# Create client
client = Anthropic(api_key=api_key)

# Make API call
response = client.messages.create(
	model="claude-sonnet-4-20250514",
	max_tokens=1024,
	messages=[
		{"role": "user", "content": "Hello Claude! Can you explain what an API is in one sentence?"}
	],
)

# Print the response
print(response.content[0].text)
