from database.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, UTC, timedelta
from sqlalchemy import DateTime, Enum, String, Text, ForeignKey

class Report(Base):
    __tablename__ = "reports"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    service_order_id: Mapped[int] = mapped_column(ForeignKey("service_orders.id"), index=True)

    diagnosis: Mapped[str] = mapped_column(Text)
    service_performed: Mapped[str] = mapped_column(Text)
    parts_replaced: Mapped[str | None] = mapped_column(Text, nullable=True)
    observations: Mapped[str | None] = mapped_column(Text, nullable=True)

    generated_at: Mapped[datetime] = mapped_column(DateTime(timezone = True), default = lambda: datetime.now(UTC))