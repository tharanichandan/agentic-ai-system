from typing import Dict, Any

from app.agents.base_agent import BaseAgent
from app.utils.llm import ask_llm


class AnalyzerAgent(BaseAgent):

    def __init__(self):
        super().__init__("Analyzer")

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:

        self.log("Analyzing information...")

        prompt = f"""
You are an AI Research Analyst.

Analyze the following research.

Research:

{task["data"]["content"]}

Provide:

1. Executive Summary

2. Key Insights

3. Strengths

4. Weaknesses

5. Future Outlook
"""

        analysis = await ask_llm(prompt)

        self.log("Analysis completed.")

        return {
            "status": "success",
            "analysis": analysis
        }