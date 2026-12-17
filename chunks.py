import os


def load_chunks(folder):
    # returns a list of (file_name, paragraph) pairs from every .txt file
    chunks = []
    for file_name in os.listdir(folder):
        if file_name.endswith(".txt"):
            path = os.path.join(folder, file_name)
            with open(path, "r", encoding="utf-8") as f:
                text = f.read()
            for paragraph in text.split("\n\n"):
                paragraph = paragraph.strip()
                if paragraph:
                    chunks.append((file_name, paragraph))
    return chunks