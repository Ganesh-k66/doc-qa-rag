import os, re
from dotenv import load_dotenv
from groq import Groq
from chunks import load_chunks
from retrieval import best_chunk

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
chunks = load_chunks("docs")
MODEL =  "qwen/qwen3.8-27b"

messages = [{"role": "system", "content":
    "You must search before answering. First reply with exactly one line: "
    "TOOL: search | INPUT: <key words from the question>. "
    "Only after you see a Result line may you reply with ANSWER: <answer>. "
    "If the Result gives a price for one item and the question asks about several, "
    "reply with exactly one line: TOOL: calc | INPUT: <the multiplication>. "
    "Answer only from the Result text. If the Result does not contain the answer, "
    "reply ANSWER: I don't know."}]
messages.append({"role": "user", "content": input("Question: ")})

steps, errors = 0, 0
while steps < 5 and errors < 10:
    try:
        reply = client.chat.completions.create(
            model=MODEL, messages=messages, tool_choice="none"
        ).choices[0].message.content.strip()
    except Exception as e:
        errors += 1
        print("Error:", e)
        continue
    steps += 1
    print(reply)

    if reply.startswith("ANSWER:"):
        break

    tool, text = re.findall(r"TOOL: (\w+) \| INPUT: (.+)", reply)[0]
    if tool == "search":
        (source, paragraph), _ = best_chunk(text, chunks)
        result = paragraph
        print("Result:", result)
    else:
        result = str(eval(text))
        print("Result:", result)

    messages.append({"role": "assistant", "content": reply})
    messages.append({"role": "user", "content": f"Result: {result}"})
