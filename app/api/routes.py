from fastapi.responses import StreamingResponse
from app.stream.stream import event_stream
from pydantic import BaseModel
from fastapi import APIRouter

from app.orchestrator.orchestrator import Orchestrator

router = APIRouter()

orchestrator = Orchestrator()


class QueryRequest(BaseModel):
    query: str


@router.post("/run")
async def run_agent(request: QueryRequest):

    result = await orchestrator.execute(request.query)

    return result
@router.get("/stream")
async def stream():

    messages = [

        "Planning started...",

        "Planning completed.",

        "Processing Batch 1...",

        "Batch 1 completed.",

        "Processing Batch 2...",

        "Batch 2 completed.",

        "Analyzing data...",

        "Analysis completed.",

        "Generating report...",

        "Report generated successfully!"
    ]

    return StreamingResponse(
        event_stream(messages),
        media_type="text/event-stream"
    )