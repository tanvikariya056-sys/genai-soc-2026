from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from groq import Groq
from dotenv import load_dotenv

import os
import gradio as gr


load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def index_documents(pdf_paths: list):
    
    # Load PDFs, split them into chunks,
    # Create embeddings and store them in ChromaDB.
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
    )

    embedding_model = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    all_chunks = []

    for pdf_path in pdf_paths:

        filename = os.path.basename(pdf_path)
        print(f"\nLoading: {filename}")

        loader = PyPDFLoader(pdf_path)
        pages = loader.load()
        print(f"Loaded {len(pages)} pages")

        chunks = splitter.split_documents(pages)
        print(f"Created {len(chunks)} chunks")  

        for chunk in chunks:

            chunk.metadata["source"] = filename
            chunk.metadata["page"] = chunk.metadata.get("page", 0) + 1

        all_chunks.extend(chunks)

    print(f"\nTotal Chunks: {len(all_chunks)}")


    vectorstore = Chroma.from_documents(
        documents=all_chunks,
        embedding=embedding_model,
        persist_directory="./chroma_store",
        collection_name="docbuddy",
    )
    
    print("Indexing Complete!")
    
    return vectorstore, len(all_chunks)



def ask(question: str, vectorstore, history=None):
    
    # Retrieve relevant chunks and generate an answer,
    # using recent conversation history for context.
    
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5,})

    raw_chunks = retriever.invoke(question)

    if len(raw_chunks) == 0:
        return (
            "I don't have that information in the uploaded documents.",
            ""
        )

    
    context_display = ""

    for i, doc in enumerate(raw_chunks, 1):

        context_display += (
            f"Source {i}\n"
            f"File : {doc.metadata['source']}\n"
            f"Page : {doc.metadata['page']}\n\n"
            f"{doc.page_content}\n\n"
        )

    system_prompt = ("Answer using ONLY the context below and the prior conversation.\n "
            "If the answer isn't there, say: 'I don't have that information in the uploaded documents.'\n "
            "After your answer, add a 'Sources:' line." )
    
    
    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Include only the most recent turns to keep the prompt small and fast
    if history:
        messages.extend(history[-10:])   # last 10 messages ≈ 5 Q&A turns

    # Current turn: retrieved context + the actual question
    messages.append(
        {
            "role": "user",
            "content": (
                f"Context:\n\n{context_display}\n\n"
                f"Question:\n{question}"
            ),
        }
    )
 
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0,
    )

    answer = response.choices[0].message.content

    return answer , context_display


def load_vectorstore():

    embedding_model = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vectorstore = Chroma(
        collection_name="docbuddy",
        persist_directory="./chroma_store",
        embedding_function=embedding_model,
    )

    return vectorstore



if os.path.exists("./chroma_store"):
    
    print("Loading existing vector database...")
    vectorstore = load_vectorstore()
else:
    vectorstore = None




def index_uploaded_files(files):
    global vectorstore

    try:
        if vectorstore is not None:
            vectorstore.delete_collection()
    
    except:
        pass
    

    if not files:
        return "Please upload at least one PDF."

    pdf_paths = [file.name for file in files]

    vectorstore, total_chunks = index_documents(pdf_paths)

    return (
        f"Indexed {len(pdf_paths)} document(s)\n"
        f"Total Chunks: {total_chunks}"
    )


def respond(message, history):

    if vectorstore is None:
        return (
            "",
            history,
            "Please index documents first."
        )

    answer, context_display = ask(message, vectorstore, history)

    history.append(
        {
            "role": "user",
            "content": message,
        }
    )

    history.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )

    return (
        "",
        history,
        context_display,
    )




with gr.Blocks(title="DocBuddy Pro") as demo:

    gr.Markdown("# DocBuddy Pro")

    status = gr.Markdown(
        "No documents indexed yet."
    )

    history = gr.State([])

    with gr.Row():

        

        with gr.Column(scale=3):

            chatbot = gr.Chatbot(
                
                height=560,
            )

            msg = gr.Textbox(
                placeholder="Ask a question about your documents...",
                label="Question",
            )

       

        with gr.Column(scale=2):

            files = gr.File(
                file_count="multiple",
                file_types=[".pdf"],
                label="Upload PDF(s)",
            )

            index_button = gr.Button(
                "Index Documents"
            )

            with gr.Accordion("Retrieved Context",open=False,):

                retrieved_context = gr.Textbox(
                    lines=20,
                    max_lines=20,
                    interactive=False,
                    
                )

    

    index_button.click(
        fn=index_uploaded_files,
        inputs=files,
        outputs=status,
    )

    msg.submit(
        fn=respond,
        inputs=[
            msg,
            history,
        ],
        outputs=[
            msg,
            chatbot,
            retrieved_context,
        ],
    )

demo.launch(share = True)