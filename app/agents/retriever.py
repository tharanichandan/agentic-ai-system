from app.utils.llm import ask_llm
from typing import Dict, Any

from app.agents.base_agent import BaseAgent


class RetrieverAgent(BaseAgent):

    def __init__(self):
        super().__init__("Retriever")

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:

        self.log("Retrieving information...")

        prompt = f"""
        You are a research assistant.

        Research the following topic in detail.

        Topic:
        {task["task"]}

        Give:
        1. Overview
        2. Latest developments
        3. Advantages
        4. Challenges
        """

        llm_response = await ask_llm(prompt)

        retrieved_data = {
            "content": llm_response
        }

        self.log("Retrieval completed.")

        return {
            "status": "success",
            "data": retrieved_data
        }