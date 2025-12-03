from groq import Groq

client = Groq(api_key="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")
lists = ["explain me js","explain me java","explain me python"]
for i in lists:


    
    response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     messages=[
             {"role": "system", "content": """ act as a explainer to explain me each topic clearly
              """},
             {"role":"user","content":i }
 
      
        ]
    )
print(response.choices[0].message.content)

