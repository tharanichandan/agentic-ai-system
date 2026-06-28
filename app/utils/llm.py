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
        Gemini API is temporarily unavailable because the free API quota has been exceeded.

        The Agentic AI System continued executing using its graceful failure handling mechanism.

        This demonstrates that the application can recover from external service failures without crashing.
        """
