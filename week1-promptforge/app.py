from groq import Groq
from dotenv import load_dotenv
import os
import gradio as gr
import json
load_dotenv()

client = Groq(api_key = os.getenv("GROQ_API_KEY"))

PERSONAS = {

    "Technical Explainer": {

        "system_prompt": "You are a concise technical explainer. Explain technical concepts in simple language using real-life analogies.",

        "few_shot_examples": [

            {
                "role": "user",
                "content": "What is RAM?"
            },
            {
                "role": "assistant",
                "content": "RAM (Random Access Memory) is your computer's short-term memory. Think of it like a study desk. Books kept on the desk are easy to access while you're studying, but when you finish and clear the desk, they're gone. Similarly, RAM temporarily stores data while programs are running."
            },

            {
                "role": "user",
                "content": "What is CPU?"
            },
            {
                "role": "assistant",
                "content": "The CPU (Central Processing Unit) is the brain of the computer. Think of it like the chef in a restaurant. The chef reads orders and prepares food, while the CPU reads instructions and performs calculations to complete tasks."
            }

        ],

        "output_format": "text"

    },

    "Debate Coach": {

        "system_prompt": """You are a debate coach. Present balanced arguments for both sides.

                        Whenever the user asks about a topic, always answer in this format:
                        
                        For:
                        ...
                        
                        Against:
                        ...
                        
                        Conclusion:
                        ...
                        """ ,
        "few_shot_examples": [

            {
                "role": "user",
                "content": "Is online learning better than classroom learning?"
            },
            {
                "role": "assistant",
                "content": "Let's examine both sides.\n\nFor: Online learning offers flexibility, lower cost and access to global resources.\n\nAgainst: Classroom learning provides face-to-face interaction, immediate feedback and better social engagement.\n\nConclusion: The better option depends on the learner's needs and learning style."
            },

            {
                "role": "user",
                "content": "Should AI replace teachers?"
            },
            {
                "role": "assistant",
                "content": "Let's examine both sides.\n\nFor: AI can personalize learning, provide instant feedback and be available 24/7.\n\nAgainst: Teachers provide emotional support, mentorship and critical thinking that AI cannot fully replace.\n\nConclusion: AI should assist teachers rather than replace them."
            }

        ],

        "output_format": "text"

    },

    "Code Reviewer": {

        "system_prompt": """Review the given code.

            Always return valid JSON.
            
            Include:
            - summary
            - issues
            - suggestions
            - rating,
            """ ,

        "few_shot_examples" : [

            {
                "role": "user",
                "content": "Review this code:\nprint('Hello World')"
            },
            {
                "role": "assistant",
                "content": """
{
    "summary": "The code is correct and prints 'Hello World'.",
    "issues": [],
    "suggestions": [
        "No improvements needed for this simple example."
    ],
    "rating": 10
}
"""
            },

            {
                "role": "user",
                "content": "Review this code:\na=10\nb=20\nprint(a+b)"
            },
            {
                "role": "assistant",
                "content": """
{
    "summary": "The code correctly prints the sum of two numbers.",
    "issues": [
        "Variable names could be more descriptive."
    ],
    "suggestions": [
        "Rename variables to improve readability.",
        "Add comments if this becomes part of a larger program."
    ],
    "rating": 9
}
"""
            }

        ],

        "output_format": "json"

    },

    "Creative Writer": {

        "system_prompt": "You are a story writer. Write creative,entertaining,exciting stories as asked by user.",

        "few_shot_examples": [

            {
                "role": "user",
                "content": "Write a short story about a lonely robot."


            },
            {
                "role": "assistant",
                "content": "Every evening, the little robot climbed the tallest hill in the scrapyard to watch the city lights. It couldn't feel warmth, but it learned that even machines can hope. One rainy night, another robot appeared beside it, proving that even the loneliest journeys can find companionship."
            },

            {
                "role": "user",
                "content": "Write a story about a magical library."
            },
            {
                "role": "assistant",
                "content": "Hidden beneath an ancient oak tree stood a library where every book wrote itself as history unfolded. Those who entered didn't just read stories—they discovered chapters about their own future, one page at a time."
            }

        ],

        "output_format": "text"

    }

}

def chatbox(message, history, persona_name , temperature):
    
    persona = PERSONAS[persona_name]
    system_prompt = persona["system_prompt"]
    if (persona["output_format"] == "json"):
        system_prompt += "\n Always return answer in valid json only."
    messages = [
        {
            "role" : "system",
            "content" : system_prompt
        }
    ]
    messages.extend(persona["few_shot_examples"])
    for msg in history:

        text = ""

        if msg["content"]:
            text = msg["content"][0]["text"]

        messages.append(
            {
                "role": msg["role"],
                "content": text
            }
        )
    messages.append(
        {
            "role" : "user",
            "content" : message
        }
    )

    if ( persona["output_format"] == "json") :

        response = client.chat.completions.create(
            model = "llama-3.3-70b-versatile" ,
            messages = messages ,
            temperature = temperature ,
            stream = False
        )

        reply = response.choices[0].message.content
        
        try:
            data = json.loads(reply)

            formatted_answer = "#Code Review\n\n"

            formatted_answer += "1) SUMMARY\n"
            formatted_answer += f"{data['summary']}\n\n"
            
            formatted_answer += "2) ISSUES\n"

            if data["issues"] :
                for issue in data["issues"]:
                    formatted_answer += f"{issue}\n"
            else:
                formatted_answer += "No issues found.\n"

            formatted_answer += "\n3) SUGGESTIONS\n"

            if data["suggestions"]:
                for suggestion in data["suggestions"]:
                    formatted_answer += f"- {suggestion}\n"
            else:
                formatted_answer += "- No suggestions.\n"

            formatted_answer += f"\n4) RATINGS:-\n{data['rating']}/10"

            yield formatted_answer

        except Exception:
            yield "Couldn't parse JSON.\n\n" + reply

    else:
        stream = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=temperature,
        stream=True
        )

        answer = ""

        for chunk in stream:

            delta = chunk.choices[0].delta.content or ""

            answer += delta

            yield answer
    
def update_system_prompt(persona_name):
    return PERSONAS[persona_name]["system_prompt"]
            

with gr.Blocks() as demo:

    gr.Markdown( """ 
        PROMPTFORGE\nExperiment with Different AI Personas
    """
    )

    with gr.Row():
        
        persona_dropdown = gr.Dropdown(
        choices = list(PERSONAS.keys()) ,
        value = "Technical Explainer" , # Default value
        label = "Choose Persona"
        )
        temperature_slider = gr.Slider(
            minimum = 0.0 ,
            maximum = 2.0 ,
            step = 0.1 ,
            value = 0.7 ,
            label = "Temperature (0 = Focused, 2 = Creative)"
        )

    with gr.Accordion("Active System Prompt", open = False):
        system_prompt_box = gr.Textbox(
            value=PERSONAS["Technical Explainer"]["system_prompt"],
            lines=18,
            interactive=False,
            label="Current System Prompt"
        )

    persona_dropdown.change(
        fn=update_system_prompt,
        inputs=persona_dropdown,
        outputs=system_prompt_box
    )

    gr.ChatInterface(
        fn=chatbox,
        chatbot=gr.Chatbot(),
        additional_inputs=[
            persona_dropdown,
            temperature_slider
        ]
    )
    
demo.launch( share = True)
       