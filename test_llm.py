import asyncio

from app.utils.llm import ask_llm


async def main():

    response = await ask_llm(
        "Explain NVIDIA AI Chips in 100 words."
    )

    print(response)


asyncio.run(main())