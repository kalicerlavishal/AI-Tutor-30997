from fastapi import APIRouter

router = APIRouter()


@router.get("/health",tags=["Health"],summary="Check application health",description="Checks whether the AI Tutor backend application is running.")
def health_check():
    return {"success": True,"message": "AI Tutor backend is running","status": "healthy"}