from pydantic import BaseModel
from typing import Any, Optional
from datetime import datetime


class ScanResultResponse(BaseModel):
    id: int
    pipeline_id: int
    scan_type: str
    status: str
    issues_found: int
    severity: str
    details: Any
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ScanTriggerResponse(BaseModel):
    message: str
    pipeline_id: int
    scans: list[ScanResultResponse]
