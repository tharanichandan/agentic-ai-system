import asyncio


async def retry_async(function, retries=3, delay=2):
    """
    Retry an async function if it fails.

    Args:
        function: async function to execute
        retries: number of retry attempts
        delay: delay (seconds) between retries
    """

    for attempt in range(1, retries + 1):
        try:
            return await function()

        except Exception as e:

            print(f"Attempt {attempt} failed: {e}")

            if attempt == retries:
                raise

            await asyncio.sleep(delay)