
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

response = client.responses.create(
    model="gpt-6.2-astra",
    instructions="You are JARVIS, a friendly and intelligent personal AI assistant. Give clear and concise answers.",
    input="Hello Jarvis! Explain what AWS EC2 is."
)

print("JARVIS:", response.output_text)
