from fastapi import APIRouter
from app.models.schemas import GenerationRequest
from app.chains.social_chains import create_parallel_generation_chain
from sse_starlette.sse import EventSourceResponse
import json
import asyncio

router = APIRouter()

@router.post("/generate")
async def generate_content(req: GenerationRequest):
    input_data = {
        "topic": req.topic,
        "industry": req.industry,
        "tone": req.tone,
        "audience": req.audience,
        "goal": req.goal,
        "keywords": ", ".join(req.keywords),
        "cta": req.cta
    }
    chain = create_parallel_generation_chain(
        model_name=req.model,
        temperature=req.temperature,
        max_tokens=req.max_tokens
    )
    
    async def event_generator():
        try:
            async for chunk in chain.astream(input_data):
                payload = {}
                for platform, message_chunk in chunk.items():
                    if isinstance(message_chunk, str) and message_chunk:
                        payload[platform] = message_chunk
                if payload:
                    yield json.dumps(payload)
        except Exception as e:
            print(f"Streaming error: {e}")
            yield json.dumps({"error": str(e)})

    return EventSourceResponse(event_generator())
