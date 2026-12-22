
from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog


def create_audit_log(db: Session, log_data: dict):
    audit_log = AuditLog(
        user_id=None,
        ip_address=log_data["ip_address"],
        endpoint=log_data["endpoint"],
        method=log_data["method"],
        status_code=log_data["status_code"],
        details="Request activity"
    )

    db.add(audit_log)
    db.commit()
    db.refresh(audit_log)

    return audit_log


def get_all_audit_logs(db: Session):
    return (
        db.query(AuditLog)
        .order_by(AuditLog.id.desc())
        .all()
    )
