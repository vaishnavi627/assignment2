from groq import Groq

client = Groq(api_key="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")
system_p = """ act as a AI notes Generator """
def note(topics,lengths):
 response = client.chat.completions.create(
     model="llama-3.3-70b-versatile",
     temperature = 2,
     max_tokens=789,
     messages=[
            {"role":"system","content":system_p },
            {"role":"system","content": """generate notes based on {topics} and {lengths} provided by user and save it in a file automatically"""},
              ])
 return response.choices[0].message.content
topic = input("Enter topic:")
length = input("Enter note length(short/medium/long)")
t = note(topic,length)
t.save("hell.txt")









   