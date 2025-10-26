import json
import re
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key="API KEY HERE")

# Load preprocessed handbook chunks
with open("school_chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

STOP_WORDS = {"what", "is", "the", "a", "an", "of", "for", "and", "in", "to", "on", "as"}

def preprocess(text):
    return [w.lower() for w in re.findall(r"\w+", text) if w.lower() not in STOP_WORDS]

def find_relevant_chunks(question, chunks, top_n=3):
    question_words = set(preprocess(question))
    scored_chunks = []

    for chunk in chunks:
        heading_words = set(preprocess(chunk["heading"]))
        content_words = set(preprocess(chunk["content"]))

        # Heading matches count double
        score = len(question_words & heading_words) * 2 + len(question_words & content_words)
        if score > 0:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(reverse=True, key=lambda x: x[0])
    top_chunks = [c[1] for c in scored_chunks[:top_n]]
    return top_chunks

def ask_school_bot(question):
    top_chunks = find_relevant_chunks(question, chunks)

    if not top_chunks:
        return "Sorry, that information was not found in the school handbook."

    # Build context string with only relevant sections
    context = "\n\n".join([f"Section: {c['heading']}\n{c['content']}" for c in top_chunks])

    prompt = f"""
You are a helpful school assistant for parents.
Use ONLY the information below from the student handbook to answer the question.
Quote or paraphrase directly. Do not invent answers. Keep the answers under 150 words.

Handbook info:
{context}

Question: {question}
"""

    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful school assistant for parents."},
                {"role": "user", "content": prompt}
            ]
        )
        return completion.choices[0].message.content

    except Exception as e:
        print(f"❌ OpenAI API error: {e}")
        return "Sorry, the bot cannot answer right now due to API issues."

# Interactive loop
if __name__ == "__main__":
    print("🏫 School Handbook Chatbot with GPT")
    print("Type 'quit' or 'exit' to stop.\n")
    while True:
        question = input("Parent: ")
        if question.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break
        print("Bot:", ask_school_bot(question), "\n")
