from fastapi import APIRouter
from data.education import education_data

router = APIRouter()

@router.get("/education")
def get_education():
  return education_data
