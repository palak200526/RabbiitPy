from google.genai import Client

client = Client(api_key="YOUR_API_KEY")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Give one insight about sales data"
)

print(response.text)