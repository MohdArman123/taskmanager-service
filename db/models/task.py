from sqlalchemy import Column, String, Text, Boolean, Integer, ForeignKey
from db.models.base import BaseModel

class Task(BaseModel):
    __tablename__ = "tasks"
    
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    completed = Column(Boolean, default=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)