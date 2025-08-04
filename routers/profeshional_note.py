from fastapi import APIRouter
from data.profeshional_Note import professional_note_data

router = APIRouter()

@router.get("/professional_note")
def get_profile():
    return professional_note_data
  