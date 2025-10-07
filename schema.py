from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from db import Base 
import uuid
from datetime import datetime

class Users(Base):
    __tablename__ = "Users"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    mail = Column(String, unique=True, index=True)
    username = Column(String, index=True, nullable=False)
    age = Column(Integer, nullable=False)
    firstName = Column(String, nullable=False)
    lastName = Column(String, nullable=False)
    middleName = Column(String, nullable=True)
    Salary = Column(Integer, nullable=True)
    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    posts = relationship("Posts", back_populates="owner")


class Posts(Base):
    __tablename__ = "Posts"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    userId = Column(String, ForeignKey("Users.id"))
    owner = relationship("Users", back_populates="posts")
