import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")

if not key:
    print("❌ GEMINI_API_KEY not found")
else:
    print("✅ GEMINI_API_KEY found")
    print("Key starts with:", key[:6])
    print("Key ends with:", key[-4:])