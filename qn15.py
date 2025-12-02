from groq import Groq
client = Groq(api_key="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")
things=("car,bus,van,auto")
topic="""Generate structured output"""
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": topic}],
)
print("dictionary")
print(response.choices[0].message.content)





