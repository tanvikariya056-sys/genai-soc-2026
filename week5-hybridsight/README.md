# Week 5 – HybridSight

HybridSight is a hybrid AI assistant that combines Retrieval-Augmented Generation (RAG), web search, image understanding, and conversational memory into a single application. It uses LangGraph to orchestrate tool usage and LangChain to integrate multiple AI capabilities.

---

## Features

- Answer general knowledge questions using Wikipedia.
- Search the web using DuckDuckGo for recent information.
- Perform Retrieval-Augmented Generation (RAG) on uploaded PDF documents.
- Analyze uploaded images using a vision model.
- Maintain conversation memory using LangGraph MemorySaver.
- Display reasoning traces showing which tools were used.
- Simple Gradio-based user interface.

---

## Project Structure

```
week5-hybridsight/
│
├── app.py
├── agent.py
├── ingest.py
├── image_utils.py
├── tools_rag.py
├── tools_vision.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
├── chroma_db/
└── screenshots/
```

---

## File Description

| File | Purpose |
|------|----------|
| `app.py` | Gradio application and user interface. |
| `agent.py` | Creates the LangGraph ReAct agent, loads tools, memory and system prompt. |
| `ingest.py` | Reads uploaded PDFs, splits them into chunks and stores embeddings in ChromaDB. |
| `image_utils.py` | Converts uploaded images into Base64 Data URI format for the vision model. |
| `tools_rag.py` | Implements the document retrieval tool for answering questions from uploaded PDFs. |
| `tools_vision.py` | Implements the image description tool using a vision model. |
| `requirements.txt` | Python dependencies required for the project. |
| `.env` | Stores API keys locally (not uploaded to GitHub). |
| `.gitignore` | Prevents sensitive files and generated folders from being committed. |

---

## Technologies Used

- Python
- LangGraph
- LangChain
- Groq API
- ChromaDB
- Sentence Transformers
- DuckDuckGo Search
- Wikipedia API
- Gradio

---

## Installation

Clone the repository

```bash
git clone https://github.com/tanvikariya056-sys/genai-soc-2026.git
```

Navigate to the project

```bash
cd genai-soc-2026/week5-hybridsight
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GROQ_API_KEY=your_api_key_here
```

Run the application

```bash
python app.py
```

---

## Usage

### General Knowledge

Ask questions such as:

- Who is Sundar Pichai?
- What is Python?

The agent automatically selects Wikipedia when appropriate.

---

### Web Search

Ask current questions such as:

- Latest AI news
- Recent NVIDIA updates

The agent uses DuckDuckGo Search.

---

### PDF Question Answering

1. Upload a PDF.
2. Wait until indexing completes.
3. Ask questions about the uploaded document.

Example:

```
Summarize the uploaded PDF.
```

---

### Image Analysis

1. Upload an image.
2. Ask an image-related question.

Examples:

```
Describe this image.
```

```
Read the text in this image.
```

```
What objects are visible in this image?
```

---

## Screenshots

### Home Page

![](screenshots/home-page.png)

---

### Wikipedia Tool

![](screenshots/wikipedia-tool.png)

---

### DuckDuckGo Search

![](screenshots/duckduckgo-tool.png)

---

### Conversation Memory

![](screenshots/memory-demo.png)

---

### PDF RAG

![](screenshots/pdf-rag.png)

---

### Vision Tool

![](screenshots/vision-tool.png)

---

### Reasoning Trace

![](screenshots/reasoning-trace.png)

---

## Files Ignored

The following files and folders are excluded using `.gitignore`.

```
venv/
__pycache__/
.env
chroma_db/
*.pyc
```

- `venv/` – Python virtual environment
- `__pycache__/` – Compiled Python files
- `.env` – Stores API keys
- `chroma_db/` – Generated vector database
- `*.pyc` – Python bytecode files

---

## Current Capabilities

- General knowledge using Wikipedia
- Recent information using DuckDuckGo Search
- Retrieval-Augmented Generation from uploaded PDFs
- Image understanding using a vision model
- Conversation memory
- Tool reasoning trace

---

## Current Limitations

- The application indexes one uploaded PDF at a time.
- A new image should be uploaded for each image analysis request.

## Notes

- The application uses LangGraph for agent orchestration and MemorySaver for conversation memory.
- PDF questions are answered using Retrieval-Augmented Generation (RAG) over the indexed document.
- Image analysis is performed using a vision model when an image-related request is made.

## Author

**Tanvi Kariya**

GitHub: https://github.com/tanvikariya056-sys