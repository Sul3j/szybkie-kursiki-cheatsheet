from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas import Technology, TechnologyWithTopics
from app.crud import (
    get_technologies,
    get_technology_by_id,
    get_technology_by_slug,
    get_technology_with_topics
)

router = APIRouter(prefix="/technologies", tags=["technologies"])


@router.get("", response_model=List[Technology])
def list_technologies(
    q: Optional[str] = Query(None, description="Search query"),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Get all technologies with optional search and pagination."""
    return get_technologies(db, q=q, limit=limit, offset=offset)


@router.get("/{tech_id}", response_model=TechnologyWithTopics)
def get_technology(
    tech_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific technology by ID with its topics."""
    tech = get_technology_with_topics(db, tech_id)
    if not tech:
        raise HTTPException(status_code=404, detail="Technology not found")
    return tech


@router.get("/slug/{slug}", response_model=TechnologyWithTopics)
def get_technology_by_slug_endpoint(
    slug: str,
    db: Session = Depends(get_db)
):
    """Get a specific technology by slug."""
    tech = get_technology_by_slug(db, slug)
    if not tech:
        raise HTTPException(status_code=404, detail="Technology not found")
    
    # Get with topics
    return get_technology_with_topics(db, tech.id)
