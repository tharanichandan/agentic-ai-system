from typing import AsyncGenerator
import asyncio


async def event_stream(messages) -> AsyncGenerator[str, None]:
    """
    Streams messages one by one.
    """

    for message in messages:
        yield f"data: {message}\n\n"

        await asyncio.sleep(1)