from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select
from app.core.db import get_session
from app.core.security import get_password_hash, verify_password, create_access_token
from app.models.user import User, UserCreate, Token
from app.core.security import get_current_user

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
def register(user_in: UserCreate, session: Session = Depends(get_session)):
    hashed_pwd = get_password_hash(user_in.password)
    db_user = User(
        email=user_in.email,
        username=user_in.username,
        hashed_password=hashed_pwd,
        role=user_in.role
    )
    session.add(db_user)
    session.commit()
    return {"status": "created"}


# app/api/auth.py

@router.post("/login", response_model=Token)  # <--- Проверь, что тут POST и правильный путь
def login(
        form_data: OAuth2PasswordRequestForm = Depends(),
        session: Session = Depends(get_session)
):
    # Логика поиска юзера...
    user = session.exec(select(User).where(User.email == form_data.username)).first()

    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    return {"access_token": create_access_token(user.email), "token_type": "bearer"}
# Добавь это в конец файла auth.py
@router.get("/me")
def get_me(current_user: User = Depends(get_current_user)):
    return {"info": "Доступ разрешен!", "user": current_user.email}