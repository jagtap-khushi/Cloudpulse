from fastapi import APIRouter, HTTPException
from app.api.models import IdentityRequest, RotationRequest, IdentityResponse
from app.services.identity_service import IdentityService
from app.services.anomaly_detection import AnomalyDetector

router = APIRouter()
identity_service = IdentityService()
anomaly_detector = AnomalyDetector()

@router.post("/identity/provision", response_model=IdentityResponse)
async def provision_identity(request: IdentityRequest):
    try:
        result = await identity_service.provision_identity(request)
        return IdentityResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/identity/rotate")
async def rotate_identity(request: RotationRequest):
    try:
        await identity_service.rotate_identity(request.identity_id)
        return {"status": "rotated", "identity_id": request.identity_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/identity/deactivate/{identity_id}")
async def deactivate_identity(identity_id: str):
    try:
        await identity_service.deactivate_identity(identity_id)
        return {"status": "deactivated", "identity_id": identity_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/identity/{identity_id}")
async def get_identity(identity_id: str):
    return await identity_service.get_identity(identity_id)

@router.get("/anomalies")
async def get_anomalies():
    return await anomaly_detector.get_recent_anomalies()
