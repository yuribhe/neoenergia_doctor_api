from fastapi import APIRouter

from app.api.controllers.conta_controller import router as conta_router

router = APIRouter()

router.include_router(conta_router)
