from google import genai
from utils.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Say hello to GolfMind in one short line."
)

print(response.text)