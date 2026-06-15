from fastapi import APIRouter

from app.api.controllers.alarmes_controller import router as alarmes_router
from app.api.controllers.conta_controller import router as conta_router

router = APIRouter()

router.include_router(conta_router)
router.include_router(alarmes_router)
