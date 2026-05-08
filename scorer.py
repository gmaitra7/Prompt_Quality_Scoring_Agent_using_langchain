from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from prompts import SYSTEM_PROMPT
import json
import os

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key="sk-xxx"
)

def evaluate_prompt(user_prompt):

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"Evaluate this prompt:\n\n{user_prompt}")
    ]

    response = llm.invoke(messages)

    try:
        result = json.loads(response.content)
        return result
    except Exception:
        return {
            "error": "Failed to parse model response",
            "raw_output": response.content
        }