from fastapi import APIRouter, Depends
from app.dependencies import require_admin
from app.models import User

router = APIRouter(prefix="/api", tags=["admin"])

@router.get("/admin/dashboard")
def admin_dashboard(current_user: User = Depends(require_admin)):
    return {
        "status": "Admin access granted",
        "activeUsers": 42
    }