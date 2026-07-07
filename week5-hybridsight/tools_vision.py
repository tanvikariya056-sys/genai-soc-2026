import os

from dotenv import load_dotenv
from groq import Groq
from langchain_core.tools import tool

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


@tool
def describe_image(image_data: str) -> str:
    """
    Describe an uploaded image.

    Use this tool whenever the user uploads
    an image or asks questions about an image.
    """

    response = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",

        messages=[
            {
                "role": "user",

                "content": [
                    {
                        "type": "text",
                        "text": (
                                    "Analyze this image in detail. "
                                    "Describe what you see, "
                                    "identify important objects, "
                                    "read any visible text, "
                                    "summarize the scene."
                                )
                    },

                    {
                        "type": "image_url",

                        "image_url": {
                            "url": image_data
                        }
                    }
                ]
            }
        ]
    )

    return response.choices[0].message.content
