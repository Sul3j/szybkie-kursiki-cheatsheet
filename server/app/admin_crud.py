from typing import List, Dict, Any
from sqlalchemy.orm import Session
from datetime import datetime

from app.models import Technology, Topic, Example
from app.schemas import (
    TechnologyCreate, TechnologyUpdate,
    TopicCreate, TopicUpdate,
    ExampleCreate, ExampleUpdate
)


def create_technology(db: Session, tech: TechnologyCreate) -> Technology:
    """Create a new technology."""
    db_tech = Technology(**tech.model_dump())
    db.add(db_tech)
    db.commit()
    db.refresh(db_tech)
    return db_tech


def update_technology(db: Session, tech_id: int, tech: TechnologyUpdate) -> Technology:
    db_tech = db.query(Technology).filter(Technology.id == tech_id).first()
    if not db_tech:
        return None
    
    update_data = tech.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_tech, key, value)
    
    db_tech.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(db_tech)
    return db_tech


def delete_technology(db: Session, tech_id: int) -> bool:
    db_tech = db.query(Technology).filter(Technology.id == tech_id).first()
    if not db_tech:
        return False
    
    db.delete(db_tech)
    db.commit()
    return True



def create_topic(db: Session, topic: TopicCreate) -> Topic:
    db_topic = Topic(**topic.model_dump())
    db.add(db_topic)
    db.commit()
    db.refresh(db_topic)
    return db_topic


def update_topic(db: Session, topic_id: int, topic: TopicUpdate) -> Topic:
    db_topic = db.query(Topic).filter(Topic.id == topic_id).first()
    if not db_topic:
        return None
    
    update_data = topic.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_topic, key, value)
    
    db_topic.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(db_topic)
    return db_topic


def delete_topic(db: Session, topic_id: int) -> bool:
    db_topic = db.query(Topic).filter(Topic.id == topic_id).first()
    if not db_topic:
        return False
    
    db.delete(db_topic)
    db.commit()
    return True


def create_example(db: Session, example: ExampleCreate) -> Example:
    db_example = Example(**example.model_dump())
    db.add(db_example)
    db.commit()
    db.refresh(db_example)
    return db_example


def update_example(db: Session, example_id: int, example: ExampleUpdate) -> Example:
    db_example = db.query(Example).filter(Example.id == example_id).first()
    if not db_example:
        return None
    
    update_data = example.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_example, key, value)
    
    db_example.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(db_example)
    return db_example


def delete_example(db: Session, example_id: int) -> bool:
    db_example = db.query(Example).filter(Example.id == example_id).first()
    if not db_example:
        return False
    
    db.delete(db_example)
    db.commit()
    return True


def export_all_data(db: Session) -> Dict[str, Any]:
    technologies = db.query(Technology).all()
    topics = db.query(Topic).all()
    examples = db.query(Example).all()
    
    return {
        "technologies": [
            {
                "id": t.id,
                "slug": t.slug,
                "name": t.name,
                "short_description": t.short_description,
                "description": t.description,
                "icon_path": t.icon_path,
                "created_at": t.created_at.isoformat(),
                "updated_at": t.updated_at.isoformat()
            } for t in technologies
        ],
        "topics": [
            {
                "id": t.id,
                "tech_id": t.tech_id,
                "title": t.title,
                "excerpt": t.excerpt,
                "content": t.content,
                "order_index": t.order_index,
                "created_at": t.created_at.isoformat(),
                "updated_at": t.updated_at.isoformat()
            } for t in topics
        ],
        "examples": [
            {
                "id": e.id,
                "topic_id": e.topic_id,
                "type": e.type,
                "language": e.language,
                "snippet": e.snippet,
                "explanation": e.explanation,
                "created_at": e.created_at.isoformat(),
                "updated_at": e.updated_at.isoformat()
            } for e in examples
        ]
    }


def import_data(db: Session, data: Dict[str, Any]) -> Dict[str, int]:
    stats = {"technologies": 0, "topics": 0, "examples": 0}
    
    for tech_data in data.get("technologies", []):
        tech = TechnologyCreate(
            slug=tech_data["slug"],
            name=tech_data["name"],
            short_description=tech_data.get("short_description"),
            description=tech_data.get("description"),
            icon_path=tech_data.get("icon_path")
        )
        create_technology(db, tech)
        stats["technologies"] += 1
    
    for topic_data in data.get("topics", []):
        topic = TopicCreate(
            tech_id=topic_data["tech_id"],
            title=topic_data["title"],
            excerpt=topic_data.get("excerpt"),
            content=topic_data.get("content"),
            order_index=topic_data.get("order_index", 0)
        )
        create_topic(db, topic)
        stats["topics"] += 1
    
    for example_data in data.get("examples", []):
        example = ExampleCreate(
            topic_id=example_data["topic_id"],
            type=example_data["type"],
            language=example_data.get("language"),
            snippet=example_data["snippet"],
            explanation=example_data.get("explanation")
        )
        create_example(db, example)
        stats["examples"] += 1
    
    return stats
