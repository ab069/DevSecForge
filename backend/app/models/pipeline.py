from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func
from app.core.database import Base


class Pipeline(Base):
    __tablename__ = "pipelines"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String, nullable=False)
    repo_url = Column(String, nullable=False)
    branch = Column(String, default="main")
    status = Column(String, default="queued")
    compliance_score = Column(Integer, default=0)
    risk_level = Column(String, default="unknown")
    findings = Column(String, default="{}")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
