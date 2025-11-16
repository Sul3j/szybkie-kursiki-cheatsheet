from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict

class TechnologyBase(BaseModel):
    slug: str = Field(..., max_length=100)
    name: str = Field(..., max_length=200)
    short_description: Optional[str] = Field(None, max_length=500)
    description: Optional[str] = None
    icon_path: Optional[str] = Field(None, max_length=500)


class TechnologyCreate(TechnologyBase):
    pass


class TechnologyUpdate(BaseModel):
    slug: Optional[str] = Field(None, max_length=100)
    name: Optional[str] = Field(None, max_length=200)
    short_description: Optional[str] = Field(None, max_length=500)
    description: Optional[str] = None
    icon_path: Optional[str] = Field(None, max_length=500)


class Technology(TechnologyBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class TechnologyWithTopics(Technology):
    topics: List['TopicSummary'] = []


class TopicBase(BaseModel):
    tech_id: int
    title: str = Field(..., max_length=300)
    excerpt: Optional[str] = Field(None, max_length=500)
    content: Optional[str] = None
    order_index: int = Field(default=0)


class TopicCreate(TopicBase):
    pass


class TopicUpdate(BaseModel):
    tech_id: Optional[int] = None
    title: Optional[str] = Field(None, max_length=300)
    excerpt: Optional[str] = Field(None, max_length=500)
    content: Optional[str] = None
    order_index: Optional[int] = None


class TopicSummary(BaseModel):
    id: int
    title: str
    excerpt: Optional[str] = None
    order_index: int
    
    model_config = ConfigDict(from_attributes=True)


class Topic(TopicBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class TopicWithExamples(Topic):
    examples: List['Example'] = []


class ExampleBase(BaseModel):
    topic_id: int
    type: str = Field(..., max_length=50)  # code, command, note
    language: Optional[str] = Field(None, max_length=50)
    snippet: str
    explanation: Optional[str] = None


class ExampleCreate(ExampleBase):
    pass


class ExampleUpdate(BaseModel):
    topic_id: Optional[int] = None
    type: Optional[str] = Field(None, max_length=50)
    language: Optional[str] = Field(None, max_length=50)
    snippet: Optional[str] = None
    explanation: Optional[str] = None


class Example(ExampleBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class AdminUserBase(BaseModel):
    username: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)


class AdminUserCreate(AdminUserBase):
    password: str = Field(..., min_length=8)


class AdminUser(AdminUserBase):
    id: int
    is_active: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    username: Optional[str] = None


class LoginRequest(BaseModel):
    username: str
    password: str


class ExportData(BaseModel):
    technologies: List[Technology]
    topics: List[Topic]
    examples: List[Example]


class ImportData(BaseModel):
    technologies: List[TechnologyCreate]
    topics: List[TopicCreate]
    examples: List[ExampleCreate]
