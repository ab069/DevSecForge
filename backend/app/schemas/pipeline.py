from pydantic import BaseModel
from typing import Any, Optional
from datetime import datetime


class PipelineCreate(BaseModel):
    name: str
    repo_url: str
    branch: str = "main"


class PipelineResponse(BaseModel):
    id: int
    user_id: int
    name: str
    repo_url: str
    branch: str
    status: str
    compliance_score: int
    risk_level: str
    findings: Any
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class PipelineStats(BaseModel):
    total: int = 0
    passing: int = 0
    failing: int = 0
    average_compliance: float = 0.0
