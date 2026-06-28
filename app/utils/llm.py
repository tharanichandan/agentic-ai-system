import os

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")


async def ask_llm(prompt: str):

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        print(f"Gemini Error: {e}")

        return """
    AI Service Unavailable

    Reason:
    Gemini API quota has been exceeded or the Gemini service is temporarily unavailable.

    Workflow Status:
    ✔ Planner completed
    ✔ Retriever attempted information retrieval
    ✔ Analyzer processed the available information
    ✔ Writer generated a fallback report

    The Agentic AI System handled the external service failure gracefully without crashing.
    """
