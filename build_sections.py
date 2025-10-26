import json
import re

# Load the handbook text downloaded from Google Docs
with open("handbook_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Split by lines
lines = text.splitlines()

chunks = []
current_heading = None
current_paragraph = []

for line in lines:
    line_clean = line.strip()

    # Heuristic: line is heading if all caps OR contains key keywords
    if len(line_clean) > 0 and (line_clean.isupper() or
                                any(keyword in line_clean for keyword in
                                    ["Policy", "Schedule", "Program", "Mission", "Values"])):

        # Save previous paragraph as a chunk
        if current_heading and current_paragraph:
            paragraph_text = "\n".join(current_paragraph).strip()
            if paragraph_text:  # avoid empty paragraphs
                chunks.append({
                    "heading": current_heading,
                    "content": paragraph_text
                })

        # Start new section
        current_heading = line_clean
        current_paragraph = []

    else:
        # Add line to current paragraph
        if line_clean:
            current_paragraph.append(line_clean)

# Save the last paragraph as a chunk
if current_heading and current_paragraph:
    paragraph_text = "\n".join(current_paragraph).strip()
    if paragraph_text:
        chunks.append({
            "heading": current_heading,
            "content": paragraph_text
        })

# Save all chunks to JSON
with open("school_chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=2, ensure_ascii=False)

print(f"✅ Handbook split into {len(chunks)} chunks and saved to school_chunks.json")
