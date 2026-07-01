from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func
from app.core.database import Base


class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(Integer, primary_key=True, index=True)
    pipeline_id = Column(Integer, ForeignKey("pipelines.id"), nullable=False)
    scan_type = Column(String, nullable=False)
    status = Column(String, default="pending")
    issues_found = Column(Integer, default=0)
    severity = Column(String, default="info")
    details = Column(String, default="{}")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
