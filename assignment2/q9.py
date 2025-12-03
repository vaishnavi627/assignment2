from groq import Groq

client = Groq(api_key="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")
files = open("code.txt","r")
imp = files.read()


    
response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     messages=[
             {"role": "system", "content": """Ask Grok to find error and return improved version. 
 → Grok finds errors
 → returns improved version.
Format the above response in a formatted JSON with error list and improved code version in a JSON block
"""},
        
            {"role": "user", "content": imp }
            
        ]
    )
print(response.choices[0].message.content)
