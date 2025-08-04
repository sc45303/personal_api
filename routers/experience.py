from fastapi import APIRouter
from data.experience import experience_data


router = APIRouter()

@router.get("/experience")
def get_experience():
  return experience_data