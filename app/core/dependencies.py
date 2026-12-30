from fastapi import Depends, HTTPException, status
from database.database import SessionLocal
from app.core.security import oauth2_scheme, decode_token
from app.models.Users import User

from sqlalchemy.orm import Session

from typing import Annotated
from app.enums.user_role import UserRole

#dependencias básicas
TokenDependency = Annotated[str, Depends(oauth2_scheme)]


#função da dependencia do banco de dados
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

DBDependency = Annotated[Session, Depends(get_db)]

#função da depencia de pegar o usuario
async def get_current_user(token: TokenDependency, db: DBDependency):
    payload = decode_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate user"
        )

    user = db.query(User).filter(User.id == payload["id"]).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Could not validate user"
        )

    return user

CurrentUserDependency = Annotated[User, Depends(get_current_user)]


#Helper de role admin
async def get_current_admin(current_user: CurrentUserDependency):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )

    return current_user

CurrentAdminDependency = Annotated[User, Depends(get_current_admin)]