from database.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, UTC, timedelta
from sqlalchemy import DateTime, Enum, String, Text, ForeignKey

from enums.status_so import StatusSO

class ServiceOrder(Base):
    __tablename__ = "service_orders"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), index=True)
    technician_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True, index=True)

    brand: Mapped[str] = mapped_column(String(50))
    model: Mapped[str] = mapped_column(String(100))
    imei: Mapped[str | None] = mapped_column(String(15), nullable=True)
    color: Mapped[str | None] = mapped_column(String(30), nullable=True)

    reported_problem: Mapped[str] = mapped_column(Text)

    deadline: Mapped[datetime] = mapped_column(
        DateTime(timezone = True), 
        default = lambda: datetime.now(UTC) + timedelta(days=7)
    )

    status: Mapped[StatusSO] = mapped_column(
        Enum(StatusSO), 
        default = StatusSO.OPEN,
        index=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone = True), 
        default = lambda: datetime.now(UTC)
    )
    
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        default=lambda: datetime.now(UTC), 
        onupdate=lambda: datetime.now(UTC)
    )