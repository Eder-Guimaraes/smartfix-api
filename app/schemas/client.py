from pydantic import BaseModel, EmailStr, ConfigDict

from datetime import datetime

class ClientCreate(BaseModel):
    name: str
    phone: str
    email: EmailStr
    cpf: str | None = None

class ClientUpdate(BaseModel):
    name: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    cpf: str | None = None

class ClientResponse(BaseModel):
    id: int
    name: str
    phone: str
    email: EmailStr
    cpf: str | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)