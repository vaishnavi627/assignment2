from groq import Groq

client = Groq(api_key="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")

def Custom(mode,content):
    
    response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     messages=[
             {"role": "system", "content": """Act as a transulator transulate the {content} by mode selected by user"""},
        
            {"role": "user", "content": mode }
            
        ]
    )
    return response.choices[0].message.content
inp = input("Select the language:(tamil/Hindi/Malayalam)")
if inp == "tamil":
   ans = "transulate the content into tamil act as a tamil transulator"
elif inp == "Malayalam":
    ans = "transulate the content into tamil act as a Malayalam transulator"
else:
    ans = "transulate the content into tamil act as a Hindi transulator"
text = input("Enter the content")
print(Custom(ans,text))