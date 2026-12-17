import re

STOP_WORDS = {"what", "is", "the", "a", "an", "of", "in", "to", "and", "how",
              "are", "each", "so", "was", "it", "does", "much"}


def simplify(word):
    # remove a common ending so "costs" becomes "cost"
    for ending in ["ing", "es", "s"]:
        if word.endswith(ending) and len(word) > len(ending) + 2:
            return word[: -len(ending)]
    return word


def words_in(text):
    # lowercase words, endings removed, stop words left out
    found = {simplify(w) for w in re.findall(r"[a-z]+", text.lower())}
    return found - STOP_WORDS


def best_chunk(question, chunks):
    # return the (file_name, paragraph) with the most shared words
    question_words = words_in(question)
    best = None
    best_score = -1
    for file_name, chunk in chunks:
        score = len(question_words & words_in(chunk))
        if score > best_score:
            best_score = score
            best = (file_name, chunk)
    return best, best_score