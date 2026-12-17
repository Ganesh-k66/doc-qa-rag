import os
from dotenv import load_dotenv
from groq import Groq
from chunks import load_chunks
from retrieval import best_chunk

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

question = "price of box?"
chunks = load_chunks("docs")
(source, context), score = best_chunk(question, chunks)

prompt = f"""Answer the question using only the text below.
If the answer is not in the text, say "I don't know."

Text (from {source}):
{context}

Question: {question}"""

response = client.chat.completions.create(    #sends the prompt to the model
    model= "qwen/qwen3.8-27b",
    messages=[{"role": "user", "content": prompt}],
)

print("Best score:", score)
print("Source:", source)
print(response.choices[0].message.content)