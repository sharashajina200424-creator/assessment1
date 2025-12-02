from groq import Groq
client = Groq(api_key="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")
topic="""one prompt that encourages chain-of-thought one that forces short answers and Compare how the model performs with and without reasoning."""
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": topic}],
)
print(response.choices[0].message.content)





