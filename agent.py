import os

from langchain_google_genai import ChatGoogleGenerativeAI


def get_llm():

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY is not configured. "
            "Please add it to your .env file."
        )

    return ChatGoogleGenerativeAI(
        model="gemini-3.6-flash",
        google_api_key=api_key
    )


def ask_ai(prompt):

    if not prompt or not prompt.strip():
        raise ValueError(
            "AI prompt cannot be empty."
        )

    llm = get_llm()

    response = llm.invoke(prompt)

    if hasattr(response, "content"):
        return response.content

    return str(response)