from fastapi import APIRouter
from app.modules.zones.router import router as zones_router
from app.modules.livreurs.router import router as livreurs_router
from app.modules.clients.router import router as clients_router
from app.modules.destinataires.router import router as destinataires_router
from app.modules.colis.router import router as colis_router
from app.modules.tracking.router import router as tracking_router

router = APIRouter()

@router.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "success",
        "message": "smartlogi api is running"
    }

router.include_router(zones_router)
router.include_router(livreurs_router)
router.include_router(clients_router)
router.include_router(destinataires_router)
router.include_router(colis_router)
router.include_router(tracking_router)