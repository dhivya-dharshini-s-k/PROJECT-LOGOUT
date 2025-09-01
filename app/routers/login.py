
from fastapi import APIRouter,Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.auth import verify_password, create_access_token
from app import crud, schemas, deps
router =APIRouter()

@router.post("/login",response_model=schemas.Token)
def login(form_data:OAuth2PasswordRequestForm =Depends(),db : Session =Depends(deps.get_db)):
    user =crud.get_user_by_username(db,form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    access_token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}
    