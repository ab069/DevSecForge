import json
from fastapi import APIRouter, Depends, HTTPException, WebSocket, WebSocketDisconnect
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.schemas.pipeline import PipelineCreate, PipelineResponse, PipelineStats
from app.services.pipeline_service import create_pipeline, get_pipelines, get_pipeline, update_pipeline, get_pipeline_stats
from app.services.scan_service import create_scan, update_scan, get_scans_by_pipeline
from app.agents.orchestrator import run_sast, run_dependency_check, run_secrets_scan, calculate_compliance

router = APIRouter(prefix="/pipelines", tags=["pipelines"])


@router.post("", response_model=PipelineResponse, status_code=201)
async def submit_pipeline(
    pipeline_in: PipelineCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pipeline = await create_pipeline(db, pipeline_in, current_user.id)
    pipeline.status = "running"
    await db.flush()

    sim_content = f"""
def get_user(request):
    user_id = request.GET.get("id")
    query = "SELECT * FROM users WHERE id = " + user_id
    return execute(query)

def render_page():
    name = request.GET.get("name")
    return f"<div>{{name}}</div>"

api_key = "sk-abcdefghijklmnopqrstuvwxyz123456"
password = "supersecretpassword123"
"""
    sim_deps = [
        {"name": "lodash", "version": "4.17.15"},
        {"name": "axios", "version": "0.19.0"},
        {"name": "express", "version": "4.17.1"},
        {"name": "fastapi", "version": "0.95.0"},
    ]

    scan_types = [
        ("sast", run_sast(sim_content)),
        ("dependency", run_dependency_check(sim_deps)),
        ("secrets", run_secrets_scan(sim_content)),
    ]

    all_findings = {}
    for scan_type, result in scan_types:
        scan = await create_scan(db, pipeline.id, scan_type)
        await update_scan(
            db, scan,
            status="completed",
            issues_found=result["issues_found"],
            severity=result["severity"],
            details=json.dumps(result),
        )
        all_findings[scan_type] = result

    score, risk = calculate_compliance(all_findings)
    pipeline = await update_pipeline(
        db, pipeline,
        status="success" if score >= 70 else "failed",
        compliance_score=score,
        risk_level=risk,
        findings=json.dumps(all_findings),
    )

    return pipeline


@router.get("", response_model=list[PipelineResponse])
async def list_pipelines(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_pipelines(db, current_user.id, skip, limit)


@router.get("/stats", response_model=PipelineStats)
async def pipeline_stats(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_pipeline_stats(db, current_user.id)


@router.get("/{pipeline_id}", response_model=PipelineResponse)
async def get_pipeline_endpoint(
    pipeline_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pipeline = await get_pipeline(db, pipeline_id)
    if not pipeline:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    return pipeline


@router.get("/{pipeline_id}/scans", response_model=list)
async def get_pipeline_scans(
    pipeline_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pipeline = await get_pipeline(db, pipeline_id)
    if not pipeline:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    scans = await get_scans_by_pipeline(db, pipeline_id)
    return scans
