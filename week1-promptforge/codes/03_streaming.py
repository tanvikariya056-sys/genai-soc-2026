import gradio as gr
from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()
client = Groq(api_key = os.getenv("GROQ_API_KEY"))



def chatbox(message,history):

    messages = [
        { "role":"system" , "content": "You are a helpful AI assistant. Give answer under 100 words."}
    ]
    messages.extend(history)
    
        
    messages.append({"role":"user","content":message})

    stream = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages = messages,
        stream = True
    )

    answer=""
    for chunk in stream:
        delta = chunk.choices[0].delta.content or ""
        answer += delta
        yield answer

demo = gr.ChatInterface(fn = chatbox , title = "My first AI Chat App.")
demo.launch(share = True)

