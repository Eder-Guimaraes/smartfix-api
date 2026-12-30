from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

from enums.status_so import StatusSO


class SOCreate(BaseModel):
    client_id: int
    technician_id: int | None = None
    brand: str = Field(max_length=50)
    model: str = Field(max_length=100)
    imei: str | None = Field(default=None, max_length=15)
    color: str | None = Field(default=None, max_length=30)
    reported_problem: str
    deadline: datetime | None = None

class SOUpdate(BaseModel):
    technician_id: int | None = None
    brand: str | None = Field(default=None, max_length=50)
    model: str | None = Field(default=None, max_length=100)
    imei: str | None = Field(default=None, max_length=15)
    color: str | None = Field(default=None, max_length=30)
    reported_problem: str | None = None
    deadline: datetime | None = None
    status: StatusSO | None = None

class SOResponse(BaseModel):
    id: int
    client_id: int
    technician_id: int | None
    brand: str
    model: str
    imei: str | None
    color: str | None
    reported_problem: str
    deadline: datetime
    status: StatusSO
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)