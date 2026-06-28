from typing import Dict, Any


from app.agents.base_agent import BaseAgent


class PlannerAgent(BaseAgent):

    def __init__(self):
        super().__init__("Planner")

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:

        self.log("Planning started...")

        query = task["query"]

        steps = [
            {
                "id": 1,
                "agent": "retriever",
                "task": f"Overview of {query}"
            },
            {
                "id": 2,
                "agent": "retriever",
                "task": f"Latest developments in {query}"
            },
            {
                "id": 3,
                "agent": "retriever",
                "task": f"Advantages and challenges of {query}"
            }
        ]

        self.log("Planning completed.")

        return {
            "status":"success",
            "steps":steps
        }