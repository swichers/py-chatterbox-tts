import logging
import torch

from fastapi import FastAPI
from src.tts_wrapper import tts
from src.voice_manager import voice_manager
from src.routes import voices_routes, synthesize_routes

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("api")

app = FastAPI(title="Chatterbox TTS Service")

app.include_router(voices_routes.router)
app.include_router(synthesize_routes.router)


@app.on_event("startup")
async def startup_event():
    if tts is None:
        logger.error("TTS Service failed to initialize!")
    logger.info(f"Loaded voices: {voice_manager.list_voices()}")


@app.get("/health")
async def health():
    """
    Check the health status of the service.

    Returns:
        dict: A dictionary containing the status and CUDA availability.
    """
    if not tts:
        return {"status": "unavailable", "cuda_available": False}
    return {"status": "ok", "cuda_available": torch.cuda.is_available()}
