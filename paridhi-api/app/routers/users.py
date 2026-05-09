from fastapi import APIRouter, Depends
from app.dependencies import get_current_user
from app.models import User
from app.schemas import UserProfile

router = APIRouter(prefix="/api", tags=["users"])

@router.get("/user/profile", response_model=UserProfile)
def get_profile(current_user: User = Depends(get_current_user)):
    return current_user