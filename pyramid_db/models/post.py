from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import timezone
from .meta import Base


class Post(Base):
    __tablename__ = "tblPosts"

    posts_id = Column(Integer, primary_key=True, index=True)
    posts_title = Column(String(200), nullable=False)
    posts_content = Column(Text, nullable=False)
    posts_author_id = Column(Integer, ForeignKey("tblUsers.users_id"))
    posts_created_at = Column(DateTime, default=timezone.utc)
    posts_updated_at = Column(DateTime, default=timezone.utc, onupdate=timezone.utc)

    # Relationship
    author = relationship("User", back_populates="posts")

    def __repr__(self):
        return f""