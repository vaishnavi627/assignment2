from groq import Groq

client = Groq(api_key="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")

system_prompt = """  Enforce output format:

{
 "heading": "",
 "points": []
}

"""
user_prompt = """
explain me about kanyakumari """
response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     messages=[
            {"role":"system","content":system_prompt},
            {"role": "user", "content": user_prompt }
        ]
    )
print( response.choices[0].message.content)