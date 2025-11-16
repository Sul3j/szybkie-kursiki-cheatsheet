from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas import Example
from app.crud import get_examples, get_example_by_id

router = APIRouter(prefix="/examples", tags=["examples"])


@router.get("", response_model=List[Example])
def list_examples(
    topic_id: Optional[int] = Query(None, description="Filter by topic ID"),
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Get all examples with optional filtering and pagination."""
    return get_examples(db, topic_id=topic_id, limit=limit, offset=offset)


@router.get("/{example_id}", response_model=Example)
def get_example(
    example_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific example by ID."""
    example = get_example_by_id(db, example_id)
    if not example:
        raise HTTPException(status_code=404, detail="Example not found")
    return example
