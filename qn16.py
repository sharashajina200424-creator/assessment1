from groq import Groq
client = Groq(api_key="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")
topic="""Automatically generate a form with 5 fields and Model fills sample input data"""
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": topic}],
)
print(response.choices[0].message.content)





