from fastapi import APIRouter
from src.voice_manager import voice_manager

router = APIRouter()


@router.get("/api/v1/voices")
async def list_voices():
    """
    Retrieve a list of available custom voices.

    Returns:
        dict: A dictionary containing a list of voice names under the key "voices".
    """
    return {"voices": voice_manager.list_voices()}
