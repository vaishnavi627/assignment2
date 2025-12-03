from groq import Groq

client = Groq(api_key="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")


def Custom(topic,role):
    
    response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     messages=[
             {"role": "system", "content": f"Act as a {topic}. Explain about {role} in simple words.explain me the topics in paragraph "
 
}
        
            
            
        ]
    )
    return response.choices[0].message.content
role = input("Enter a role:(teacher,friend,strict mentor,programmer)")
topic = input("Enter a topic:(java,python,js)")
print(Custom(role,topic))
