import requests

GOOGLE_DOC_URL = "https://docs.google.com/document/d/1mgAldOnUNUf4VMnLBVDLdHEjOimOwoHOGtr7bCL5cGM/export?format=txt"

try:
    response = requests.get(GOOGLE_DOC_URL, timeout=10)
    if response.status_code == 200:
        handbook_text = response.text
        with open("handbook_text.txt", "w", encoding="utf-8") as f:
            f.write(handbook_text)
        print("✅ Handbook text saved to handbook_text.txt")
    else:
        print("⚠️ Could not fetch Google Doc:", response.status_code)
except Exception as e:
    print("❌ Error fetching Google Doc:", e)
