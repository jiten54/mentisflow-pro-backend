
from fastapi import APIRouter
from app.services.ai_service import run_llm
from app.utils.cache import get_cache, set_cache
from app.workers.celery_app import process_ai

router = APIRouter()

@router.post("/sync")
def sync_ai(prompt: str):
    cached = get_cache(prompt)
    if cached:
        return {"source": "cache", "result": cached}
    result = run_llm(prompt)
    set_cache(prompt, result)
    return {"source": "llm", "result": result}

@router.post("/async")
def async_ai(prompt: str):
    task = process_ai.delay(prompt)
    return {"task_id": task.id}
