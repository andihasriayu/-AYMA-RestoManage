from sqlalchemy.orm import Session

from app.business_logic.audit_log_tracker import (
    LogEntry,
    memory_log_tracker
)

from app.data_access import audit_log_repository


def record_activity(
    db: Session,
    ip_address: str,
    endpoint: str,
    method: str,
    status_code: int
):
    entry = LogEntry(
        ip_address=ip_address,
        endpoint=endpoint,
        status_code=status_code
    )

    memory_log_tracker.record_log(entry)

    audit_log_repository.create_audit_log(db, {
        "ip_address": ip_address,
        "endpoint": endpoint,
        "method": method,
        "status_code": status_code
    })

    return entry


def get_audit_summary():
    return memory_log_tracker.get_summary()


def get_audit_history(db: Session):
    return audit_log_repository.get_all_audit_logs(db)