from groq import Groq

client = Groq(api_key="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")
inputs = input("Enter a content:")
response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     temperature = 2,
     max_tokens=789,
     messages=[
            {"role":"system","content": inputs},
              ])
print(response.choices[0].message.content)






   