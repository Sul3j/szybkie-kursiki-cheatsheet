from typing import Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
import os
import shutil
from pathlib import Path

from app.db import get_db
from app.auth import get_current_user
from app.models import AdminUser
from app.schemas import (
    Technology, TechnologyCreate, TechnologyUpdate,
    Topic, TopicCreate, TopicUpdate,
    Example, ExampleCreate, ExampleUpdate
)
from app.admin_crud import (
    create_technology, update_technology, delete_technology,
    create_topic, update_topic, delete_topic,
    create_example, update_example, delete_example,
    export_all_data, import_data
)

router = APIRouter(prefix="/admin", tags=["admin"])

# Directory for uploaded icons
UPLOAD_DIR = Path("uploads/icons")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


# Technologies Admin Endpoints
@router.post("/technologies", response_model=Technology, status_code=status.HTTP_201_CREATED)
def create_technology_endpoint(
    tech: TechnologyCreate,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Create a new technology (admin only)."""
    return create_technology(db, tech)


@router.put("/technologies/{tech_id}", response_model=Technology)
def update_technology_endpoint(
    tech_id: int,
    tech: TechnologyUpdate,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Update a technology (admin only)."""
    updated_tech = update_technology(db, tech_id, tech)
    if not updated_tech:
        raise HTTPException(status_code=404, detail="Technology not found")
    return updated_tech


@router.delete("/technologies/{tech_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_technology_endpoint(
    tech_id: int,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Delete a technology (admin only)."""
    if not delete_technology(db, tech_id):
        raise HTTPException(status_code=404, detail="Technology not found")
    return None


# Topics Admin Endpoints
@router.post("/topics", response_model=Topic, status_code=status.HTTP_201_CREATED)
def create_topic_endpoint(
    topic: TopicCreate,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Create a new topic (admin only)."""
    return create_topic(db, topic)


@router.put("/topics/{topic_id}", response_model=Topic)
def update_topic_endpoint(
    topic_id: int,
    topic: TopicUpdate,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Update a topic (admin only)."""
    updated_topic = update_topic(db, topic_id, topic)
    if not updated_topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    return updated_topic


@router.delete("/topics/{topic_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_topic_endpoint(
    topic_id: int,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Delete a topic (admin only)."""
    if not delete_topic(db, topic_id):
        raise HTTPException(status_code=404, detail="Topic not found")
    return None


# Examples Admin Endpoints
@router.post("/examples", response_model=Example, status_code=status.HTTP_201_CREATED)
def create_example_endpoint(
    example: ExampleCreate,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Create a new example (admin only)."""
    return create_example(db, example)


@router.put("/examples/{example_id}", response_model=Example)
def update_example_endpoint(
    example_id: int,
    example: ExampleUpdate,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Update an example (admin only)."""
    updated_example = update_example(db, example_id, example)
    if not updated_example:
        raise HTTPException(status_code=404, detail="Example not found")
    return updated_example


@router.delete("/examples/{example_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_example_endpoint(
    example_id: int,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Delete an example (admin only)."""
    if not delete_example(db, example_id):
        raise HTTPException(status_code=404, detail="Example not found")
    return None


# Icon Upload Endpoint
@router.post("/upload/icon")
async def upload_icon(
    file: UploadFile = File(...),
    current_user: AdminUser = Depends(get_current_user)
):
    """Upload an icon file (admin only)."""
    # Validate file type
    allowed_extensions = {".svg", ".png", ".jpg", ".jpeg"}
    file_ext = Path(file.filename).suffix.lower()
    
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"File type not allowed. Allowed types: {', '.join(allowed_extensions)}"
        )
    
    # Generate unique filename
    filename = f"{file.filename}"
    file_path = UPLOAD_DIR / filename
    
    # Save file
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    return {
        "filename": filename,
        "path": f"/uploads/icons/{filename}",
        "size": file_path.stat().st_size
    }


# Export/Import Endpoints
@router.get("/export")
def export_data(
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Export all data from the database (admin only)."""
    return export_all_data(db)


@router.post("/import")
def import_data_endpoint(
    data: Dict[str, Any],
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """Import data into the database (admin only)."""
    stats = import_data(db, data)
    return {
        "message": "Data imported successfully",
        "stats": stats
    }
