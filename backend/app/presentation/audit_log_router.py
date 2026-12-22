from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.business_logic import audit_log_service
from app.schemas.audit_log_schema import AuditLogResponse


router = APIRouter(
    prefix="/audit-logs",
    tags=["Audit Logs"]
)


@router.get("/summary")
def get_audit_summary():
    return audit_log_service.get_audit_summary()


@router.get("/", response_model=list[AuditLogResponse])
def get_audit_history(db: Session = Depends(get_db)):
    return audit_log_service.get_audit_history(db)