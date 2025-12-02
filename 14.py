from groq import Groq
client = Groq(api_key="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")
topic="""Ask the user for domain: medical, travel, code Set system prompt based on selection."""
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": topic}],
)
print(response.choices[0].message.content)
