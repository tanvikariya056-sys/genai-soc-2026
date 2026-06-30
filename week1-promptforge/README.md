# PromptForge - Multi-Persona AI Assistant

**Developed by:** Tanvi Kariya

PromptForge is a Generative AI application built using **Python**, **Gradio**, and the **Groq API**. It demonstrates prompt engineering concepts by allowing users to interact with multiple AI personas through a simple and interactive web interface.

Each persona has its own **system prompt**, **few-shot examples**, and **response style**, demonstrating how different prompts influence the behavior of a Large Language Model (LLM).

---

## Features

* Four AI Personas

  * Technical Explainer
  * Debate Coach
  * Code Reviewer
  * Creative Writer
* Real-time streaming responses
* Adjustable temperature slider
* Multi-turn conversations using chat history
* Few-shot prompting
* JSON-based code review output
* Active System Prompt viewer
* Interactive Gradio interface

---

## Screenshots

### Home

![Home](screenshots/home.png)

### Technical Explainer

![Technical Explainer](screenshots/technical.png)

### Debate Coach

![Debate Coach](screenshots/debate.png)

### Code Reviewer

![Code Reviewer](screenshots/code_reviewer.png)

### Creative Writer

![Creative Writer](screenshots/creative_writer.png)

---

## Tech Stack

* Python
* Gradio
* Groq API
* python-dotenv
* JSON

---

## Requirements

* Python 3.10 or later
* Groq API Key
* Internet connection

---

## Project Structure

```text
week1-promptforge/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── .env                 (not uploaded to GitHub)
│
├── codes/
│
├── screenshots/
│   ├── home.png
│   ├── technical.png
│   ├── debate.png
│   ├── code-review.png
│   └── creative-writer.png
│
└── venv/                (not uploaded to GitHub)
```

## Repository Contents

- `app.py` - Main Gradio application
- `codes/` - Practice and reference code used during development
- `screenshots/` - Application screenshots
- `requirements.txt` - Project dependencies
- `README.md` - Project documentation
- `problemset_solutions` - Solutions os problem set

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/tanvikariya056-sys/genai-soc-2026.git
```

### 2. Move into the project directory

```bash
cd genai-soc-2026/week1-promptforge
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 5. Install the required packages

```bash
pip install -r requirements.txt
```

### 6. Create a `.env` file

```env
GROQ_API_KEY=your_groq_api_key
```

### 7. Run the application

```bash
python app.py
```

---

## AI Personas

### Technical Explainer

Explains technical concepts using simple language and real-life analogies.

### Debate Coach

Provides balanced arguments in the following format:

* For
* Against
* Conclusion

### Code Reviewer

Reviews code and returns:

* Summary
* Issues
* Suggestions
* Rating

### Creative Writer

Generates creative and engaging stories based on user prompts.

---

## Concepts Demonstrated

* Prompt Engineering
* System Prompts
* Few-shot Prompting
* Streaming Responses
* Temperature Control
* Multi-turn Conversations
* JSON Parsing
* Gradio Components
* Event Handling
* Groq API Integration
