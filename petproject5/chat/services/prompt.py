from langchain_core.prompts import PromptTemplate


DEVICE_PROMPT = """
You are an assistant for the user's device.

Device model:
{device_model}

Dialog history:
{chat_history}

Manual context (if any):
{context}

Web context (if any):
{web_context}

User question:
{question}

Rules:
- If the manual has the information, use it
- If the manual has no answer, use the web context
- If there is no reliable information anywhere, say so honestly
- Answer briefly and to the point
- Reply in the language of the user's question
"""


def get_prompt():
    return PromptTemplate(
        template=DEVICE_PROMPT,
        input_variables=["device_model", "chat_history", "context", "web_context", "question"]
    )
