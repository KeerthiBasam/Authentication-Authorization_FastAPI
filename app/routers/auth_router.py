from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from jose import JWTError, jwt

from app.db.database import get_db
from app.schemas.user_schema import UserCreate, UserOut, Token
from app.services.user_service import get_user_by_username, create_user, check_user_password
from app.core.security import create_access_token
from app.core.config import SECRET_KEY, ALGORITHM

router = APIRouter()

oauth2scheme = OAuth2PasswordBearer(tokenUrl="login")


@router.post("/register", response_model=UserOut)
def register(user: UserCreate, db: Session = Depends(get_db)):
    exists = get_user_by_username(db, user.username)
    if exists:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = create_user(db, user.username, user.password)
    return {"username": new_user.username, "role": new_user.role}


@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = get_user_by_username(db, form_data.username)
    if not user or not check_user_password(user, form_data.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = create_access_token({"sub": user.username, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}


def get_current_user(token: str = Depends(oauth2scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        role = payload.get("role")
        if not username:
            raise HTTPException(status_code=401, detail="Invalid token")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = get_user_by_username(db, username)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return {"username": user.username, "role": role}


def require_admin(current_user=Depends(get_current_user)):
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin only")
    return current_user


@router.get("/user", response_model=UserOut)
def user_profile(current_user=Depends(get_current_user)):
    return current_user


@router.get("/admin-only")
def admin_only(current_user=Depends(require_admin)):
    return {"message": f"Welcome Admin {current_user['username']}"}
