from fastapi import APIRouter
from data.skills import skills_data

router = APIRouter()

@router.get("/skills")
def get_skills():
  return skills_data