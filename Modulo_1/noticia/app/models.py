from pydantic import BaseModel, Field
from datetime import datetime

class NewsCreate(BaseModel):
    title: str = Field(..., min_length=5)
    content: str = Field(..., min_length=20)
    author: str = Field(..., min_length=3)

class News(NewsCreate):
    id: int
    created_at: datetime
