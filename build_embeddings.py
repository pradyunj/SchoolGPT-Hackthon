from openai import OpenAI
import json

client = OpenAI(api_key="API KEY HERE")

# Load paragraph chunks
with open("school_chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)
int
embeddings_list = []

for chunk in chunks:
    text = chunk["content"]
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    vector = response.data[0].embedding
    embeddings_list.append({
        "heading": chunk["heading"],
        "content": text,
        "embedding": vector
    })

# Save embeddings to JSON
with open("embeddings.json", "w", encoding="utf-8") as f:
    json.dump(embeddings_list, f, indent=2)

print(f"✅ Created embeddings for {len(embeddings_list)} chunks")
