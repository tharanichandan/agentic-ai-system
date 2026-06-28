import asyncio
from typing import Dict, Any

from app.agents.planner import PlannerAgent
from app.agents.retriever import RetrieverAgent
from app.agents.analyzer import AnalyzerAgent
from app.agents.writer import WriterAgent

from app.utils.retry import retry_async
from app.utils.batching import create_batches


class Orchestrator:

    def __init__(self):
        self.planner = PlannerAgent()
        self.retriever = RetrieverAgent()
        self.analyzer = AnalyzerAgent()
        self.writer = WriterAgent()

    async def execute(self, query: str) -> Dict[str, Any]:

        try:

            # Step 1: Plan
            plan = await self.planner.execute({
                "query": query
            })

            # Step 2: Create batches
            retrieval_results = []

            batches = create_batches(plan["steps"], batch_size=2)

            for batch in batches:

                print(f"\nProcessing Batch ({len(batch)} tasks)")

                results = await asyncio.gather(
                    *[
                        retry_async(
                            lambda task=task: self.retriever.execute(task)
                        )
                        for task in batch
                    ],
                    return_exceptions=True
                )

                retrieval_results.extend(results)

            # Step 3: Keep only successful retrievals
            successful_results = [
                result for result in retrieval_results
                if not isinstance(result, Exception)
            ]

            if not successful_results:
                raise Exception("All retrieval tasks failed.")

            # Step 4: Analyze
            analysis = await self.analyzer.execute(
                successful_results[0]
            )

            # Step 5: Write report
            report = await self.writer.execute(
                analysis
            )

            return report

        except Exception as e:

            return {
                "status": "failed",
                "error": str(e),
                "message": "Workflow terminated gracefully."
            }