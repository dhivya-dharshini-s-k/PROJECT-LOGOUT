from fastapi import APIRouter, Depends
from app.deps import get_current_user
from app import models, schemas


router = APIRouter()

@router.get("/me", response_model=schemas.UserRead)
def read_current_user(current_user: models.User = Depends(get_current_user)):
    return current_user
