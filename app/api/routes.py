from fastapi import APIRouter

from app.api.controllers.alarmes_controller import router as alarmes_router
from app.api.controllers.conta_controller import router as conta_router
from app.api.controllers.doctor_home_controller import router as doctor_home_router
from app.api.controllers.solar_controller import router as solar_router

router = APIRouter()

router.include_router(conta_router)
router.include_router(alarmes_router)
router.include_router(doctor_home_router)
router.include_router(solar_router)
