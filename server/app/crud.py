from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_

from app.models import Technology, Topic, Example

def get_technologies(
    db: Session,
    q: Optional[str] = None,
    limit: int = 100,
    offset: int = 0
) -> List[Technology]:
    query = db.query(Technology)
    
    if q:
        search_term = f"%{q}%"
        query = query.filter(
            or_(
                Technology.name.ilike(search_term),
                Technology.short_description.ilike(search_term),
                Technology.description.ilike(search_term)
            )
        )
    
    return query.offset(offset).limit(limit).all()


def get_technology_by_id(db: Session, tech_id: int) -> Optional[Technology]:
    return db.query(Technology).filter(Technology.id == tech_id).first()


def get_technology_by_slug(db: Session, slug: str) -> Optional[Technology]:
    return db.query(Technology).filter(Technology.slug == slug).first()


def get_technology_with_topics(db: Session, tech_id: int) -> Optional[Technology]:
    return db.query(Technology).options(
        joinedload(Technology.topics)
    ).filter(Technology.id == tech_id).first()


def get_topics(
    db: Session,
    tech_id: Optional[int] = None,
    q: Optional[str] = None,
    limit: int = 100,
    offset: int = 0
) -> List[Topic]:
    query = db.query(Topic)
    
    if tech_id:
        query = query.filter(Topic.tech_id == tech_id)
    
    if q:
        search_term = f"%{q}%"
        query = query.filter(
            or_(
                Topic.title.ilike(search_term),
                Topic.excerpt.ilike(search_term),
                Topic.content.ilike(search_term)
            )
        )
    
    query = query.order_by(Topic.order_index.asc(), Topic.id.asc())
    return query.offset(offset).limit(limit).all()


def get_topic_by_id(db: Session, topic_id: int) -> Optional[Topic]:
    return db.query(Topic).filter(Topic.id == topic_id).first()


def get_topic_with_examples(db: Session, topic_id: int) -> Optional[Topic]:
    return db.query(Topic).options(
        joinedload(Topic.examples)
    ).filter(Topic.id == topic_id).first()

def get_examples(
    db: Session,
    topic_id: Optional[int] = None,
    limit: int = 100,
    offset: int = 0
) -> List[Example]:
    query = db.query(Example)
    
    if topic_id:
        query = query.filter(Example.topic_id == topic_id)
    
    return query.offset(offset).limit(limit).all()


def get_example_by_id(db: Session, example_id: int) -> Optional[Example]:
    return db.query(Example).filter(Example.id == example_id).first()
