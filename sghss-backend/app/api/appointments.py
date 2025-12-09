from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app import models
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/api/appointments", tags=["appointments"])

class AppointmentCreate(BaseModel):
    patient_id: str
    professional_id: str
    unit_id: str | None = None
    start: datetime
    end: datetime
    type: str = "in-person"

@router.post("/")
def create_appointment(payload: AppointmentCreate, db: Session = Depends(get_db)):
    # verificação simples de conflito
    conflict = db.query(models.Appointment).filter(
        models.Appointment.professional_id == payload.professional_id,
        models.Appointment.start < payload.end,
        models.Appointment.end > payload.start
    ).first()
    if conflict:
        raise HTTPException(status_code=409, detail="Time slot conflict")
    appt = models.Appointment(**payload.dict())
    db.add(appt)
    db.commit()
    db.refresh(appt)
    return {"id": appt.id, "status": appt.status}

@router.put("/{appointment_id}/cancel")
def cancel_appointment(appointment_id: str, db: Session = Depends(get_db)):
    appt = db.query(models.Appointment).filter(models.Appointment.id == appointment_id).first()
    if not appt:
        raise HTTPException(status_code=404, detail="Not found")
    appt.status = "cancelled"
    db.commit()
    return {"id": appt.id, "status": appt.status}
