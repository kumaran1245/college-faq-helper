import os
from dotenv import load_dotenv

load_dotenv()
k = os.getenv("AI_API_KEY") or ""
print("length:", len(k))
print("first 4 characters:", k[:4])
print("has a space or tab:", any(c.isspace() for c in k))
print("has a quote:", '"' in k or "'" in k)