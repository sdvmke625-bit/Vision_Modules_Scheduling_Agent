import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Reply ONLY with this JSON:\n{\"status\":\"SUCCESS\"}",
    config=types.GenerateContentConfig(
        temperature=0.2,
        max_output_tokens=50
    )
)

print("=" * 60)
print("Response Type:")
print(type(response))

print("\n" + "=" * 60)
print("Response Object:")
print(response)

print("\n" + "=" * 60)
print("Has text attribute?")
print(hasattr(response, "text"))

print("\n" + "=" * 60)
print("response.text:")
try:
    print(response.text)
except Exception as e:
    print(e)

print("\n" + "=" * 60)
print("response.model_dump():")

try:
    print(response.model_dump())
except Exception as e:
    print(e)

print("\n" + "=" * 60)
print("Candidates:")

try:
    print(response.candidates)
except Exception as e:
    print(e)

print("\n" + "=" * 60)
print("Done")