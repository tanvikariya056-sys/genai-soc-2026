# DocBuddy Pro

A Retrieval-Augmented Generation (RAG) application that allows users to upload one or more PDF documents, ask questions about them, and receive grounded answers with source citations.

Built as the **Week 2 Mini Project** for **MSoC 2026 – Generative AI Track**.

---

## Features

- Upload multiple PDF documents
- Automatic document chunking
- Semantic search using ChromaDB
- HuggingFace sentence embeddings
- Question answering using Groq LLM
- Source citations with filename and page number
- Retrieved Context panel showing retrieved chunks
- Persistent vector database
- Anti-hallucination prompting
- Multi-document retrieval
- Follow-up conversation support using recent chat history

---

## What is RAG?

Retrieval-Augmented Generation (RAG) combines information retrieval with a Large Language Model.

Instead of relying only on the model's own knowledge, relevant document chunks are first retrieved from a vector database. Those chunks are then provided to the LLM, allowing it to generate answers that are grounded in the uploaded documents.

This helps reduce hallucinations and makes responses more reliable.

---

# Project Structure

```text
week2-docbuddy/
│
├── app.py
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
│
├── screenshots/
│   ├── main_interface.png
│   ├── retrieved_context.png
│   ├── multiple_pdfs.png
│   ├── multiple_pdfs2.png
│   ├── conversation_memory.png
│   └── outof_context_question.png
│
├── chroma_store/              (generated automatically)
├── .gradio/                   (generated automatically)
├── venv/                      (local virtual environment)
└── .env                       (contains API key)
```

---

# Repository Contents

### Included in GitHub

| File / Folder | Purpose |
|---------------|---------|
| `app.py` | Main application containing document indexing, retrieval, Groq integration and Gradio UI. |
| `README.md` | Project documentation. |
| `requirements.txt` | Python dependencies required to run the project. |
| `.env.example` | Template showing required environment variables. |
| `.gitignore` | Prevents unnecessary or sensitive files from being uploaded. |
| `screenshots/` | Screenshots demonstrating the application's functionality. |

---

### Not Uploaded to GitHub

| File / Folder | Reason |
|---------------|--------|
| `.env` | Contains the private Groq API key. |
| `venv/` | Local virtual environment. Can be recreated using `requirements.txt`. |
| `chroma_store/` | Generated vector database. Automatically created after indexing documents. |
| `.gradio/` | Temporary Gradio configuration files generated locally. |

---

# Installation

Clone the repository

```bash
git clone https://github.com/tanvikariya056-sys/genai-soc-2026.git
```

Move into the project directory

```bash
cd week2-docbuddy
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GROQ_API_KEY=your_api_key_here
```

Run the application

```bash
python app.py
```

---

# How It Works

1. Upload one or more PDF documents.
2. Click **Index Documents**.
3. The PDFs are:
   - Loaded using PyPDFLoader
   - Split into chunks
   - Embedded using HuggingFace Embeddings
   - Stored in ChromaDB
4. Ask questions related to the uploaded documents.
5. The application retrieves the most relevant chunks.
6. Groq generates an answer using only the retrieved context.
7. The retrieved chunks are displayed in the **Retrieved Context** panel.

---

# Technologies Used

- Python
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Groq API
- Gradio
- PyPDF
- python-dotenv

---

# Testing

The application was tested using multiple PDF documents to verify retrieval quality, source citations, and response accuracy.

## In-Document Questions

Questions related to the uploaded PDFs were asked to verify that:

- Relevant document chunks were retrieved.
- Answers were generated only from the uploaded documents.
- Source citations correctly displayed the filename and page number.
- Retrieved Context showed the chunks used to generate the answer.

---

## Out-of-Document Questions

Questions whose answers were **not present** in the uploaded PDFs were asked to verify the anti-hallucination behavior.

The application correctly responded that the requested information was not available in the uploaded documents instead of generating unsupported answers.

---

## Multi-Document Retrieval

Multiple PDF documents were uploaded simultaneously to verify that:

- Questions were answered using the correct document.
- Source citations identified the appropriate document and page number.
- Questions requiring information from different documents retrieved the most relevant chunks.

---

## Conversation Memory

Follow-up questions were tested to verify that recent conversation history was considered while answering.

Examples include questions referring to previous responses (such as "Explain it further" or "Tell me more about that topic"), demonstrating that the application maintains conversational context.

# Screenshots

## Main Interface

![Main Interface](screenshots/main_interface.png)

---

## Retrieved Context

![Retrieved Context](screenshots/retrieved_context.png)

---

## Multiple PDF Retrieval

![Multiple PDFs](screenshots/multiple_pdfs.png)

---

## Multi-Document Retrieval Example

![Multiple PDFs Example](screenshots/multiple_pdfs2.png)

---

## Conversation Memory

*(Extension Challenge Implemented)*

The application supports follow-up questions by passing the recent conversation history to the language model along with the retrieved document context.

Example:

- "What is Python?"
- "Tell me more about it."

The model is able to understand the follow-up question using recent chat history.

![Conversation Memory](screenshots/conversation_memory.png)

---

## Out-of-Context Question

![Out-of-Context Question](screenshots/outof_context_questions.png)

---

# Extension Challenge Implemented

The following optional extension from Week 2 has been implemented:

- Conversation Memory
  - Supports follow-up questions by including recent chat history in the prompt before the retrieved context.

Possible future improvements:

- Streaming responses
- Per-document filtering
- Chunk count analytics
- Better typo handling
- Hybrid search
- Duplicate document detection
- Improved UI

---

# Learning Outcomes

Through this project I learned:

- How Retrieval-Augmented Generation (RAG) works
- Document loading using PyPDFLoader
- Chunking using RecursiveCharacterTextSplitter
- Creating embeddings using HuggingFace models
- Vector search using ChromaDB
- Prompt grounding to reduce hallucinations
- Source citation generation
- Building interactive interfaces with Gradio
- Managing conversation history for follow-up questions

---

# Author

**Tanvi Kariya**

MSoC 2026 – Generative AI Track

Week 2 Mini Project – **DocBuddy Pro**