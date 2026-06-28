from typing import Dict, Any

from app.agents.base_agent import BaseAgent
from app.utils.llm import ask_llm


class WriterAgent(BaseAgent):

    def __init__(self):
        super().__init__("Writer")

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:

        self.log("Generating report...")

        prompt = f"""
You are a professional technical report writer.

Using the analysis below, generate a professional executive report.

Analysis:

{task["analysis"]}

Generate:

# Title

# Executive Summary

# Main Findings

# Recommendations

# Conclusion
"""

        report = await ask_llm(prompt)

        self.log("Report generation completed.")

        return {
            "status": "success",
            "report": report
        }