from fastapi import APIRouter
from data.profile import profile_data

router = APIRouter()

@router.get("/profile")
def get_profile():
    return profile_data
  