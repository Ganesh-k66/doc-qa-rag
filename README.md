# Doc Q&A with RAG

A small question-answering tool. It reads your text documents, finds the paragraph that best matches a question, and asks an AI model to answer from that paragraph only.

## How it works

1. **Read the documents.** `chunks.py` reads every `.txt` file in the `docs` folder and splits each one into paragraphs.
2. **Find the best paragraph.** `retrieval.py` removes common words and word endings, counts the words each paragraph shares with the question, and keeps the paragraph with the highest count.
3. **Ask the model.** `doc_qa.py` sends the best paragraph and the question to the Groq API, with the rule to answer only from that text, or say "I don't know".

## Project files

- `doc_qa.py`: the main program.
- `chunks.py`: reads and splits the documents.
- `retrieval.py`: scores paragraphs against the question.
- `ask_once.py`: a short test that sends one question to the model.
- `agent.py`: an experiment in which the model chooses between a document search and a calculator. It's less reliable than `doc_qa.py`.
- `docs/`: the source documents.
- `.env`: holds your Groq API key. Create it yourself and never upload it.

## Setup

1. Install the libraries:
   pip install -r requirements.txt

3. Create a file named `.env` in the project folder, with one line:
    GROQ_API_KEY=your_key_here

   Get a key from the Groq console.

## Run it 
python doc_qa.py

To change the question, edit the `question` line in `doc_qa.py`.

## Limits

- Word matching misses synonyms. For example, "price" won't match "costs" unless the words share an ending.
- Each question uses one paragraph, so answers that span several paragraphs may be missed.
- The question is fixed in the code. Typed input would be a simple next step.
- The agent in `agent.py` gave wrong arithmetic in testing, so use `doc_qa.py` for real answers.

## Testing

Tested by hand on two small documents. The question "price of box?" returns "300 rupees" from `prices.txt`, which is the correct answer.
