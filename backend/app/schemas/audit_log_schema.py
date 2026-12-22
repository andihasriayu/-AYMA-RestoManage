from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class AuditLogResponse(BaseModel):
    id: int
    user_id: Optional[int] = None
    ip_address: str
    endpoint: str
    method: str
    status_code: int
    details: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)