import json
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.scan import ScanResult


async def create_scan(db: AsyncSession, pipeline_id: int, scan_type: str) -> ScanResult:
    scan = ScanResult(
        pipeline_id=pipeline_id,
        scan_type=scan_type,
        status="pending",
        issues_found=0,
        severity="info",
        details="{}",
    )
    db.add(scan)
    await db.flush()
    await db.refresh(scan)
    return scan


async def get_scans_by_pipeline(db: AsyncSession, pipeline_id: int) -> list[ScanResult]:
    result = await db.execute(
        select(ScanResult)
        .where(ScanResult.pipeline_id == pipeline_id)
        .order_by(ScanResult.created_at.desc())
    )
    return list(result.scalars().all())


async def update_scan(db: AsyncSession, scan: ScanResult, **kwargs) -> ScanResult:
    for key, value in kwargs.items():
        setattr(scan, key, value)
    await db.flush()
    await db.refresh(scan)
    return scan


async def get_scan(db: AsyncSession, scan_id: int) -> ScanResult | None:
    result = await db.execute(select(ScanResult).where(ScanResult.id == scan_id))
    return result.scalar_one_or_none()
