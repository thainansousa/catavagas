from fastapi import FastAPI

from src.presentation.routers.status_api import router as status_router

app = FastAPI()

app.include_router(status_router)