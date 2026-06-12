from sqlalchemy import Column, Integer, String
from core.database import Base, engine

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    password = Column(String)
    role = Column(String, default="user")

# create tables in database
Base.metadata.create_all(bind=engine)