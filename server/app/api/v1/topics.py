from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas import Topic, TopicWithExamples
from app.crud import get_topics, get_topic_by_id, get_topic_with_examples

router = APIRouter(prefix="/topics", tags=["topics"])


@router.get("", response_model=List[Topic])
def list_topics(
    tech_id: Optional[int] = Query(None, description="Filter by technology ID"),
    q: Optional[str] = Query(None, description="Search query"),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Get all topics with optional filtering, search and pagination."""
    return get_topics(db, tech_id=tech_id, q=q, limit=limit, offset=offset)


@router.get("/{topic_id}", response_model=TopicWithExamples)
def get_topic(
    topic_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific topic by ID with its examples."""
    topic = get_topic_with_examples(db, topic_id)
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    return topic
