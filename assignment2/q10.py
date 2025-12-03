from groq import Groq

client = Groq(api_key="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")

def Custom(sprompt,stemperature,smodel):
    
    response = client.chat.completions.create(
     model=smodel,
     temperature=stemperature,
     messages=[
             {"role": "system", "content": sprompt},
        
        
            
        ]
    )
    return response.choices[0].message.content
prompt = input("Write a prompt")
temperature = int(input("Write temperature"))
model = input("select a model(llama-3.3-70b-versatile/llama-2.3-70b-versatile)")

print(Custom(prompt,temperature,model))