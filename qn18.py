from groq import Groq
client = Groq(api_key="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")
topic="""Send a prompt Ask the model to "improve this prompt"""
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role":"system","content":"Replace original prompt",
               "role": "user", "content": "topic"}],
    response_format={"type": "json_object"}
)
print(response.choices[0].message.content)






