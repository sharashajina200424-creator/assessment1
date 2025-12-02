from groq import Groq
client = Groq(api_key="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")
completion = client.chat.completions.create(
    topic="""who is the father of our nation""",
    model="llama-3-370b-versatile",
    messages=[{"role": "user", "content": "topic"}],
    temperature=1,
    max_completion_tokens=8192,
    top_p=1,
)
print(response.choices[0].message.content)