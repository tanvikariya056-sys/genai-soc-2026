 # AgentX – AI Research Agent

AgentX is an AI-powered research assistant built using **LangGraph**, **LangChain**, **Groq**, and **Gradio**. It follows the **ReAct (Reason + Act)** pattern, allowing the agent to intelligently decide when to use external tools such as **Wikipedia**, **DuckDuckGo Search**, and a **custom Date Tool**.

The agent also supports **multi-turn conversation memory** and provides a transparent **Reasoning Trace** showing which tools were used to generate the final response.

---

## Features

- ReAct-based AI agent using LangGraph
- Intelligent tool selection through function calling
- Wikipedia integration for factual and encyclopedic information
- DuckDuckGo Search for recent and real-time information
- Custom Date Tool
- Multi-turn conversation memory using `MemorySaver`
- Agent Reasoning Trace for tool transparency
- Interactive Gradio web interface
- Configurable recursion limit to prevent infinite loops
- Modular and extensible project structure

---

## Tech Stack

- Python
- LangGraph
- LangChain
- Groq
- Llama 3.3
- Gradio
- DuckDuckGo Search
- Wikipedia API

---

## Project Structure

```text
week3-agentx/
│
├── screenshots/
│   ├── home-page.png
│   ├── wikipedia-tool.png
│   ├── memory-demo.png
│   ├── date-tool.png
│   ├── duckduckgo-tool.png
│   ├── multi-tool-agent.png
│   └── reasoning-trace.png
│
├── agent.py
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── .env
├── venv/
├── __pycache__/
└── .gradio/
```

---

## File Description

| File / Folder | Description |
|---------------|-------------|
| `agent.py` | Implements the AI agent using LangGraph. It defines the language model, tools, memory, system prompt, reasoning trace, and agent execution logic. |
| `app.py` | Creates the Gradio user interface and connects user interactions with the AI agent. |
| `requirements.txt` | Lists all Python packages required to run the project. |
| `README.md` | Project documentation. |
| `screenshots/` | Contains screenshots used in this README. |
| `.env.example` | Example environment variable file showing the required API key format. |
| `.gitignore` | Specifies files and folders ignored by Git. |

---

## Ignored Files

The following files and folders are intentionally excluded from version control:

| File / Folder | Reason |
|---------------|--------|
| `.env` | Contains the Groq API key and other sensitive information. |
| `venv/` | Local Python virtual environment that can be recreated using `requirements.txt`. |
| `__pycache__/` | Automatically generated Python cache files. |
| `.gradio/` | Local Gradio configuration and cache files. |

---

## Installation

Clone the repository:

```bash
git clone https://github.com/tanvikariya056-sys/genai-soc-2026.git
```

Navigate to the project directory:

```bash
cd genai-soc-2026/week3-agentx
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file inside the project directory.

```env
GROQ_API_KEY=your_groq_api_key
```

---

## Running the Project

Start the Gradio application:

```bash
python app.py
```

The application will open locally in your default web browser.

---

## Screenshots

### Home Page

Shows the initial interface of AgentX.

![Home Page](screenshots/home-page.png)

---

### Wikipedia Tool

The agent automatically selects Wikipedia for factual and historical questions.

![Wikipedia Tool](screenshots/wikipedia-tool.png)

---

### Conversation Memory

Demonstrates multi-turn conversation memory using LangGraph's `MemorySaver`.

![Memory Demo](screenshots/memory-demo.png)

---

### Date Tool

Shows the custom tool used to retrieve the current date.

![Date Tool](screenshots/date-tool.png)

---

### DuckDuckGo Search

Demonstrates web search for recent and real-time information.

![DuckDuckGo Tool](screenshots/duckduckgo-tool.png)

---

### Multiple Tool Usage

Shows the agent selecting the most appropriate tools before generating the final response.

![Multiple Tool Usage](screenshots/multi-tool-agent.png)

---

### Agent Reasoning Trace

Displays every tool called by the agent along with its input.

![Reasoning Trace](screenshots/reasoning-trace.png)

---

## Sample Queries

### Wikipedia

```text
Who is Sundar Pichai?
```

### DuckDuckGo Search

```text
Latest AI news
```

```text
Today's weather in Ahmedabad
```

### Conversation Memory

```text
Who is Sundar Pichai?
```

Followed by:

```text
From which institute has he graduated?
```

### Date Tool

```text
What is today's date?
```

---

## Working

```text
                 User Query
                      │
                      ▼
           LangGraph ReAct Agent
                      │
          Chooses Appropriate Tool
                      │
      ┌──────────┬──────────────┬──────────┐
      ▼          ▼              ▼
 Wikipedia   DuckDuckGo     Date Tool
      │          │              │
      └──────────┴──────────────┘
                      │
                      ▼
             Tool Responses
                      │
                      ▼
          LLM Generates Answer
                      │
                      ▼
         Displays Reasoning Trace
```

---

## Concepts Implemented

- Large Language Models (LLMs)
- AI Agents
- ReAct Pattern
- Tool Calling
- Function Calling
- LangGraph
- LangChain
- Conversation Memory
- Prompt Engineering
- Streaming Responses
- Gradio Interface

---

## Future Improvements

- Support additional search providers
- Persistent memory using SQLite
- Retrieval-Augmented Generation (RAG)
- PDF document search
- Voice input and speech output
- Multi-agent workflows
- Export conversation history

---

## Author

**Tanvi Kariya**

GitHub: https://github.com/tanvikariya056-sys