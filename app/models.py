from sqlalchemy import String, Integer, ForeignKey,Column, Float,Boolean,DateTime
from app.database import Base
from sqlalchemy.orm import relationship
from datetime import datetime





class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key = True)
    username = Column(String, nullable = False)
    email = Column(String, nullable = False)
    password = Column(String, nullable = False)

    is_active = Column(Boolean, default=True)

    urls = relationship("ShortURL", back_populates="owner", cascade="all, delete-orphan")


    def __repr__(self):
        return self.username
    



class ShortURL(Base):
    __tablename__ = "short_urls"
    id = Column(Integer, primary_key=True, index=True)
    original_url = Column(String, nullable=False)
    short_code = Column(String, unique=True, index=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    owner = relationship("User", back_populates="urls")

    clicks = relationship("Click", back_populates="url", cascade="all, delete-orphan")

    

class Click(Base):
    __tablename__ = "clicks"
    id = Column(Integer, primary_key=True, index=True)
    ip_address = Column(String, nullable=True)
    user_agent = Column(String, nullable=True)
    country = Column(String, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

    url_id = Column(Integer, ForeignKey("short_urls.id", ondelete="CASCADE"), nullable=False)
    url = relationship("ShortURL", back_populates="clicks")
