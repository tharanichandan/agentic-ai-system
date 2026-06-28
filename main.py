from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="Agentic AI System",
    description="Multi-Agent AI System for Complex Task Execution",
    version="1.0.0"
)

app.include_router(router)


@app.get("/", tags=["Home"])
async def home():
    return {
        "status": "success",
        "message": "Welcome to the Agentic AI System!"
    }