from datetime import datetime, timezone
from sqlalchemy.orm import Session

from app.models.monitor import Monitor, MonitorStatus
from app.core.timer_manager import start_timer, cancel_timer
from app.services.alert_service import fire_alert


def handle_timer_expiry(device_id: str, db_factory):
    db = db_factory()

    try:
        monitor = db.get(Monitor, device_id)

        if not monitor:
            return

        monitor.status = MonitorStatus.DOWN

        db.commit()

        fire_alert(device_id)

    finally:
        db.close()


def create_monitor(db: Session, payload, db_factory):
    monitor = Monitor(
        id=payload.id,
        timeout=payload.timeout,
        alert_email=payload.alert_email,
    )

    db.add(monitor)
    db.commit()
    db.refresh(monitor)

    start_timer(
        monitor.id,
        monitor.timeout,
        lambda device_id: handle_timer_expiry(device_id, db_factory),
    )

    return monitor


def heartbeat(db: Session, monitor: Monitor, db_factory):
    monitor.status = MonitorStatus.ACTIVE
    monitor.last_heartbeat_at = datetime.now(timezone.utc)

    db.commit()

    start_timer(
        monitor.id,
        monitor.timeout,
        lambda device_id: handle_timer_expiry(device_id, db_factory),
    )


def pause_monitor(db: Session, monitor: Monitor):
    monitor.status = MonitorStatus.PAUSED

    db.commit()

    cancel_timer(monitor.id)
