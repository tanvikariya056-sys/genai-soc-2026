import os
import datetime

from dotenv import load_dotenv

from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from langgraph.errors import GraphRecursionError

from langchain_groq import ChatGroq
from langchain_core.tools import tool

from langchain_community.tools import (
    DuckDuckGoSearchRun,
    WikipediaQueryRun,
)

from langchain_community.utilities import WikipediaAPIWrapper

from tools_rag import search_documents
from tools_vision import describe_image


load_dotenv()





llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),

)





@tool
def get_current_date() -> str:
    """
    Returns today's date.

    Use this tool whenever the user asks
    about today's date, latest events,
    current year, or recent information.
    """

    return datetime.date.today().isoformat()





search = DuckDuckGoSearchRun(
    description=(
        "Search the web for current events, "
        "recent news, live information, latest updates, "
        "or anything after 2024."
    )
)

wiki = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper(top_k_results=2),
    description=(
        "Look up encyclopedic knowledge. "
        "Use for definitions, historical facts, "
        "scientific concepts and notable people."
    ),
)





tools = [
    search,
    wiki,
    get_current_date,
    search_documents,
    describe_image,
]




TODAY = datetime.date.today().isoformat()

SYSTEM_PROMPT = f"""
You are HybridSight, an intelligent AI assistant.

Today's date is {TODAY}.

You have access to five tools:

1. DuckDuckGo Search
   - Use for current events, latest news,
     live information and anything after 2024.

2. Wikipedia
   - Use for historical facts,
     definitions, concepts and biographies.

3. PDF Search
   - If one or more PDFs have been uploaded, ALWAYS search them first before using your own knowledge.
     Assume uploaded documents are the primary source of truth.
     Only answer from your own knowledge if the uploaded documents do not contain the answer.

4. Vision Tool
   - Use ONLY when the user uploads
     an image or asks about an image.

5. Current Date Tool
   - Use whenever today's date
     or current year is required.

Rules:

- Always choose the most appropriate tool.

- Never guess if a tool can provide
  more accurate information.

- Do NOT mention which tool was used or how you obtained the answer in your response.

- If no information is found,
  clearly say so instead of hallucinating.

- Provide clear, structured answers.
"""





memory = MemorySaver()





agent = create_react_agent(
    model=llm,
    tools=tools,
    checkpointer=memory,
    prompt=SYSTEM_PROMPT,
)


DEFAULT_CONFIG_EXTRA = {
    "recursion_limit": 12
}


def run_agent_with_trace(user_input: str, session_id: str):

    trace_log = []
    final_answer = ""

    config = {
        "configurable": {
            "thread_id": session_id
        },
        **DEFAULT_CONFIG_EXTRA,
    }

    try:

        for event in agent.stream(

            {
                "messages": [
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            },

            config=config,
            stream_mode="values",

        ):

            last_msg = event["messages"][-1]

            if hasattr(last_msg, "tool_calls") and last_msg.tool_calls:

                for tc in last_msg.tool_calls:

                    trace_log.append(

                        f"Tool : {tc['name']}\n"
                        f"Input : {tc['args']}"
                    )

            elif last_msg.type == "ai" and not last_msg.tool_calls:

                final_answer = last_msg.content

    except GraphRecursionError:

        final_answer = (
            "The agent exceeded the maximum "
            "reasoning steps."
        )

    except Exception as e:

        final_answer = f"Error : {e}"

    trace = (
        "\n\n".join(trace_log)
        if trace_log
        else "No tools used."
    )

    return final_answer, trace