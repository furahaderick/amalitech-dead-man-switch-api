from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from starlette.status import HTTP_404_NOT_FOUND

from app.core.database import get_db, SessionLocal
from app.models.monitor import Monitor
from app.schemas.monitor import MonitorCreate, MonitorResponse
from app.services.monitor_service import create_monitor, heartbeat, pause_monitor

router = APIRouter(prefix="/api/v1/monitors", tags=["Monitor Management"])


@router.post(
    "",
    response_model=dict[str, str | MonitorResponse],
    status_code=status.HTTP_201_CREATED,
)
def register_new_monitor(payload: MonitorCreate, db: Session = Depends(get_db)):
    # Check for duplicate monitor
    existing_monitor = db.get(Monitor, payload.id)

    if existing_monitor:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Monitor with ID {payload.id} already exists",
        )

    new_monitor = create_monitor(db, payload, SessionLocal)

    return {"message": "Monitor created", "monitor": new_monitor}


@router.post("/{id}/heartbeat")
def send_heartbeat(id: str, db: Session = Depends(get_db)):
    monitor = db.get(Monitor, id)

    if not monitor:
        raise HTTPException(
            status_code=HTTP_404_NOT_FOUND, detail="Monitor does not exist"
        )

    heartbeat(db, monitor, SessionLocal)

    return {"message": "Heartbeat received"}


@router.post("/{id}/pause")
def pause_monitor_timer(id: str, db: Session = Depends(get_db)):
    monitor = db.get(Monitor, id)

    if not monitor:
        raise HTTPException(
            status_code=HTTP_404_NOT_FOUND, detail="Monitor does not exist"
        )

    pause_monitor(db, monitor)

    return {"message": "Monitor paused"}


# My developer choice -> Check monitor
@router.get("/{id}", response_model=MonitorResponse)
def check_on_monitor(id: str, db: Session = Depends(get_db)):
    monitor = db.get(Monitor, id)

    if not monitor:
        raise HTTPException(
            status_code=HTTP_404_NOT_FOUND, detail="Monitor does not exist"
        )

    return monitor
