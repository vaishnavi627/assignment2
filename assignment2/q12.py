from groq import Groq

client = Groq(api_key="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")

def Custom(domain):
    
    response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     messages=[
             {"role": "system", "content": """you are a Topic-Based Chatbot"
              chat with me with the selcted {domain} by the user"""},
        
            {"role": "user", "content": mode }
            
        ]
    )
    return response.choices[0].message.content
inp = input("Select a domain:(medical, travel, code)")
if inp == "medical":
   ans = "explain me about medical"
elif inp == "friend":
    ans = "explain me about travel"
else:
    ans = "explain me about code"
Custom(ans)