from fastapi import APIRouter
from data.contact import contact_data

router = APIRouter()

@router.get("/contact")
def get_contact():
  return contact_data