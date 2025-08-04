from fastapi import APIRouter
from data.stats import stats_data


router = APIRouter()

@router.get("/stats")
def get_stats():
  return stats_data