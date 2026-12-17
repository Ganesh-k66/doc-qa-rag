import os                           #program read settings
from dotenv import load_dotenv     #loads the function that reads the .env file.
from groq import Groq              #loads client, sends requests to the model.

load_dotenv()                                  # read the .env file & sends to model
client = Groq(api_key=os.getenv("GROQ_API_KEY")) # connect with your key

response = client.chat.completions.create(
    model= "qwen/qwen3.8-27b",                  # which model to use
    messages=[{"role":"user","content": "What is RAG? Answer in two sentences."}],
)
print(response.choices[0].message.content)