from pydantic import BaseModel, ConfigDict

from datetime import datetime

class ReportCreate(BaseModel):
    service_order_id: int
    diagnosis: str
    service_performed: str
    parts_replaced: str | None = None
    observations: str | None = None

class ReportUpdate(BaseModel):
    diagnosis: str | None = None
    service_performed: str | None = None
    parts_replaced: str | None = None
    observations: str | None = None

class ReportResponse(BaseModel):
    id: int
    service_order_id: int
    diagnosis: str
    service_performed: str
    parts_replaced: str | None = None
    observations: str | None = None
    generated_at: datetime

    model_config = ConfigDict(from_attributes=True)