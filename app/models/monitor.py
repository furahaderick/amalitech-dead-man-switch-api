from datetime import datetime
from sqlalchemy import DateTime, Enum as SqlEnum, func
from sqlalchemy.orm import Mapped, mapped_column
from enum import Enum

from app.core.database import Base


class MonitorStatus(Enum):
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    DOWN = "DOWN"


class Monitor(Base):
    __tablename__ = "monitors"

    id: Mapped[str] = mapped_column(primary_key=True)
    timeout: Mapped[int]
    status: Mapped[MonitorStatus] = mapped_column(
        SqlEnum(MonitorStatus, values_callable=lambda enum: [e.value for e in enum]),
        nullable=False,
        default=MonitorStatus.ACTIVE,
    )
    last_heartbeat_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
    alert_email: Mapped[str | None]
