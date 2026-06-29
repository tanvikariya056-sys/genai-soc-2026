from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()

client = Groq(api_key = os.getenv("GROQ_API_KEY"))

conversation = [
    {"role" : "system" , "content" : "You are a concise technical explainer. Keep responses under 80 words." }
]

def chat( user_message : str) -> str :
    conversation.append({ "role" : "user" , "content" : user_message})
    response = client.chat.completions.create(
        model = "llama-3.3-70b-versatile" ,
        messages = conversation , 
        temperature = 0.7,
        max_tokens = 200
    )

    reply = response.choices[0].message.content
    conversation.append({"role":"assistant" , "content" : reply})
    return reply


#print(chat("What the system has told you about answers?"))
#print(chat("Explain what is AI ML?"))
#print(chat("Expand the length of this answer."))

"""User input questions"""
print("\nAI Chatbot is ready!")
print("Type your message below.")
print("Type 'exit' to quit.\n")
while True:
    user_input = input("You: ")
    if (user_input.lower() == "exit"):
        break
    print("AI:", chat(user_input))


