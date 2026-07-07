import uuid
import gradio as gr

from agent import agent, DEFAULT_CONFIG_EXTRA
from ingest import index_pdf
from image_utils import image_to_data_uri
from tools_vision import describe_image



def handle_pdf_upload(file):
    if file is None:
        return "No file uploaded."

    return index_pdf(file.name)




def chat(message, image, history, session_id):

    if not message or not message.strip():
        return history, session_id, ""

    history = history or []

    

    if image is not None and ("image" in message.lower() or "photo" in message.lower() or "picture" in message.lower()):

        data_uri = image_to_data_uri(image)

        try:
            final_answer = describe_image.invoke(
                {"image_data": data_uri}
            )
        except Exception as e:
            final_answer = f"Vision Error: {e}"

        history = history + [
            {
                "role": "user",
                "content": message,
            },
            {
                "role": "assistant",
                "content": final_answer,
            },
        ]

        return history, session_id, "Tool Used: Vision"

    

    config = {
        "configurable": {
            "thread_id": session_id
        },
        **DEFAULT_CONFIG_EXTRA,
    }

    trace_log = []
    final_answer = ""

    try:

        for event in agent.stream(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": message,
                    }
                ]
            },
            config=config,
            stream_mode="values",
        ):

            last = event["messages"][-1]

            if getattr(last, "tool_calls", None):

                for tc in last.tool_calls:
                    trace_log.append(
                        f"→ {tc['name']}: {tc['args']}"
                    )

            elif last.type == "ai" and not last.tool_calls:
                final_answer = last.content

    except Exception as e:
        final_answer = f"Error: {e}"

    history = history + [
        {
            "role": "user",
            "content": message,
        },
        {
            "role": "assistant",
            "content": final_answer,
        },
    ]

    trace = "\n".join(trace_log)

    if not trace:
        trace = "No tools were called."

    return history, session_id, trace




with gr.Blocks(title="HybridSight") as demo:

    session_id = gr.State(
        value=lambda: str(uuid.uuid4())
    )

    gr.Markdown(
    """
    # HybridSight

    A Hybrid AI Agent with RAG, Web Search, Vision and Memory.
    
    Upload an image and ask "Describe this image" to analyze it.
   """
)

    with gr.Row():

        pdf_upload = gr.File(
            label="Upload PDF",
            file_types=[".pdf"],
        )

        image_upload = gr.Image(
            label="Upload Image (Optional)",
            type="filepath",
        )

    index_status = gr.Textbox(
        label="PDF Indexing Status",
        interactive=False,
    )

    pdf_upload.change(
        handle_pdf_upload,
        inputs=pdf_upload,
        outputs=index_status,
    )

    chatbot = gr.Chatbot(
        height=420,
        label="Conversation",
    )

    msg_box = gr.Textbox(
        placeholder="Ask anything...",
        label="Your Question",
    )

    submit_btn = gr.Button(
        "Send",
        variant="primary",
    )

    with gr.Accordion(
        "Agent Reasoning Trace",
        open=False,
    ):
        trace_box = gr.Textbox(
            label="Tools Called During Last Response",
            lines=6,
            interactive=False,
        )

    submit_btn.click(
        chat,
        inputs=[
            msg_box,
            image_upload,
            chatbot,
            session_id,
        ],
        outputs=[
            chatbot,
            session_id,
            trace_box,
        ],
    ).then(
        lambda: "",
        outputs=msg_box,
    ).then(
        lambda: None,
        outputs=image_upload,
    )

    msg_box.submit(
        chat,
        inputs=[
            msg_box,
            image_upload,
            chatbot,
            session_id,
        ],
        outputs=[
            chatbot,
            session_id,
            trace_box,
        ],
    ).then(
        lambda: "",
        outputs=msg_box,
    ).then(
        lambda: None,
        outputs=image_upload,
    )


if __name__ == "__main__":
    demo.launch(share=True)