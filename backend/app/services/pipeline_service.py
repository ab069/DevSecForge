import json
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.pipeline import Pipeline
from app.models.scan import ScanResult
from app.schemas.pipeline import PipelineCreate, PipelineStats


async def create_pipeline(db: AsyncSession, pipeline_in: PipelineCreate, user_id: int) -> Pipeline:
    pipeline = Pipeline(
        user_id=user_id,
        name=pipeline_in.name,
        repo_url=pipeline_in.repo_url,
        branch=pipeline_in.branch,
        status="queued",
        findings="{}",
    )
    db.add(pipeline)
    await db.flush()
    await db.refresh(pipeline)
    return pipeline


async def get_pipelines(db: AsyncSession, user_id: int, skip: int = 0, limit: int = 50) -> list[Pipeline]:
    result = await db.execute(
        select(Pipeline)
        .where(Pipeline.user_id == user_id)
        .order_by(Pipeline.created_at.desc())
        .offset(skip)
        .limit(limit)
    )
    return list(result.scalars().all())


async def get_pipeline(db: AsyncSession, pipeline_id: int) -> Pipeline | None:
    result = await db.execute(select(Pipeline).where(Pipeline.id == pipeline_id))
    return result.scalar_one_or_none()


async def update_pipeline(db: AsyncSession, pipeline: Pipeline, **kwargs) -> Pipeline:
    for key, value in kwargs.items():
        setattr(pipeline, key, value)
    await db.flush()
    await db.refresh(pipeline)
    return pipeline


async def get_pipeline_stats(db: AsyncSession, user_id: int) -> PipelineStats:
    result = await db.execute(
        select(
            func.count(Pipeline.id).label("total"),
            func.sum(func.cast(Pipeline.compliance_score >= 70, func.Integer)).label("passing"),
            func.sum(func.cast(Pipeline.compliance_score < 70, func.Integer)).label("failing"),
            func.coalesce(func.avg(Pipeline.compliance_score), 0).label("avg_score"),
        ).where(Pipeline.user_id == user_id)
    )
    row = result.one()
    return PipelineStats(
        total=row.total or 0,
        passing=row.passing or 0,
        failing=row.failing or 0,
        average_compliance=round(float(row.avg_score), 1),
    )
