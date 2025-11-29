from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import timezone
from .meta import Base

class User(Base):
    __tablename__ = "tblUsers"

    users_id = Column(Integer, primary_key=True, index=True)
    users_username = Column(String(50), unique=True, nullable=False)
    users_email = Column(String(100), unique=True, nullable=False)
    users_full_name = Column(String(100))
    users_created_at = Column(DateTime, default=timezone.utc)

    # Relationship
    posts = relationship("Post", back_populates="author")

    def __repr__(self):
        return f""