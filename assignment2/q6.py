from groq import Groq

client = Groq(api_key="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")

def Custom(lengths):
    
    response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     messages=[
             {"role": "system", "content": """ f"explain me a half the {lengths}/2 summary about water" give me the length of the user inputed content as well """},
             
        
            
            
        ]
    )
    return response.choices[0].message.content
inp = input("give a content")
length = len(inp)
print(length)
print(Custom(length))

