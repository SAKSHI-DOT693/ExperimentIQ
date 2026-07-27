from llm.prompts import SYSTEM_PROMPT
from llm.gemini_provider import GeminiProvider
from llm.response_parser import clean_response


def ask_ai(question, df):
    """
    Generate AI response.
    """

    provider = GeminiProvider()

    prompt = f"""
{SYSTEM_PROMPT}

Dataset Summary:

{df.to_string(index=False)}

User Question:

{question}
"""

    response = provider.generate(prompt)

    return clean_response(response)