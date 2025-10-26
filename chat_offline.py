import json
import re

# Load preprocessed handbook chunks
with open("school_chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

# Stop words to ignore when matching
STOP_WORDS = {"what", "is", "the", "a", "an", "of", "for", "and", "in", "to", "on", "as"}

# Preprocess text into words (remove stopwords, lowercase)
def preprocess(text):
    return [w.lower() for w in re.findall(r"\w+", text) if w.lower() not in STOP_WORDS]

# Find top relevant chunks based on question
def find_relevant_chunks(question, chunks, top_n=2):
    question_words = set(preprocess(question))
    scored_chunks = []

    for chunk in chunks:
        heading_words = set(preprocess(chunk["heading"]))
        content_words = set(preprocess(chunk["content"]))

        # Score: heading matches count double
        score = len(question_words & heading_words) * 2 + len(question_words & content_words)
        if score > 0:
            scored_chunks.append((score, chunk))

    # Sort chunks by score descending
    scored_chunks.sort(reverse=True, key=lambda x: x[0])

    # Return top_n chunks
    top_chunks = [c[1] for c in scored_chunks[:top_n]]
    return top_chunks

# Interactive chatbot loop
def main():
    print("🏫 School Handbook Chatbot (Offline Version)")
    print("Type 'quit' or 'exit' to stop.\n")

    while True:
        question = input("Parent: ")
        if question.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break

        relevant_chunks = find_relevant_chunks(question, chunks)

        if not relevant_chunks:
            print("Bot: Sorry, that information was not found in the school handbook.\n")
        else:
            # Combine top chunks into answer
            answer = "\n\n".join([f"Section: {c['heading']}\n{c['content']}" for c in relevant_chunks])
            # Limit output for long answers
            print("Bot:", answer[:2000] + ("..." if len(answer) > 2000 else ""), "\n")

if __name__ == "__main__":
    main()
