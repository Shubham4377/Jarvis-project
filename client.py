from openai import OpenAI

client = OpenAI(
    api_key= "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"
)


completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud"},
    {"role": "user", "content": "what is coding"}
  ]
)

print(completion.choices[0].message.content)