from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from app.database import Base

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    project_name = Column(String)
    file_path = Column(String)
    status = Column(String, default="uploaded")

    created_at = Column(DateTime, default=datetime.utcnow)