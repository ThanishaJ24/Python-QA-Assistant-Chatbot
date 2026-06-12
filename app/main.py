import uvicorn
import os
from fastapi import FastAPI
from dotenv import load_dotenv
from app.routes import chat_route

load_dotenv()

app = FastAPI()
app.include_router(chat_route.router)

async def main():
    config = uvicorn.Config(
        app="main:app",
        host=os.getenv("HOST"),
        port=int(os.getenv("PORT")),
        reload=True,
        log_level="info"
    )
    server = uvicorn.Server(config)
    await server.serve()