import io
import logging
from typing import Optional

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from src.tts_wrapper import tts

router = APIRouter()
logger = logging.getLogger(__name__)


class SynthesisRequest(BaseModel):
    text: str
    voice: Optional[str] = None
    temperature: Optional[float] = None
    cfg_weight: Optional[float] = None
    exaggeration: Optional[float] = None


@router.post("/api/v1/synthesize")
async def synthesize(request: SynthesisRequest):
    """
    Synthesize text to speech using the Chatterbox TTS model.

    This endpoint accepts text and optional parameters to control the synthesis process,
    such as voice selection, temperature, CFG weight, and exaggeration.

    Args:
        request (SynthesisRequest): The synthesis request parameters.

    Returns:
        StreamingResponse: A streaming response containing the generated audio in WAV format.

    Raises:
        HTTPException: If the TTS service is unavailable or an error occurs during synthesis.
    """
    if not tts:
        raise HTTPException(status_code=503, detail="TTS Service unavailable")

    try:
        kwargs = {}

        if request.temperature is not None:
            kwargs["temperature"] = request.temperature
        if request.cfg_weight is not None:
            kwargs["cfg_weight"] = request.cfg_weight
        if request.exaggeration is not None:
            kwargs["exaggeration"] = request.exaggeration

        result = tts.synthesize(text=request.text, voice=request.voice, **kwargs)

        return StreamingResponse(io.BytesIO(result), media_type="audio/wav")

    except Exception as e:
        logger.error(f"Error processing request: {e}")
        raise HTTPException(status_code=500, detail=str(e))
