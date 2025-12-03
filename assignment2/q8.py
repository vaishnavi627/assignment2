from groq import Groq

client = Groq(api_key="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")

def Custom(prompt):
    
 response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     messages=[
             {"role": "system", "content": prompt
              },
        
        
            
        ]
 )
 return response.choices[0].message.content
inp = input("Enter a prompt")
lists =[]
t = lists.append(inp)
rlists = []
output1= Custom(lists)
rlists.append(output1)
print(rlist)

Custom(rlist)