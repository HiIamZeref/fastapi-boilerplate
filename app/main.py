from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app_boilerplate.api import api_router
from app_boilerplate.settings import get_settings

# Get settings
settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    description="API Boilerplate for Email Service - A microservice template for sending emails to users",
    version=settings.APP_VERSION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/ping", tags=["Health Check"])
async def ping():
    """
    Ping endpoint to check the API status.
    This endpoint returns a simple message to confirm that the API is running.
    Usage: Send a GET request to /ping.
    Response: JSON object with a message "pong".
    Example response: {"message": "pong"}
    """
    return {"message": "pong"}



app.include_router(api_router)
