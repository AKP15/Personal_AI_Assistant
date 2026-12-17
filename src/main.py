
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from src.api.routes import router


app = FastAPI(
            title="AI Personal Assistant API",
            description="Local LLM powered AI Assistant",
            version="1.0.0",
                    )

app.include_router(router)
@app.get("/")
def root():
    return {
            "message": "AI Personal Assistant API is running",
            "docs": "/docs",
            "health": "/health",
        }


