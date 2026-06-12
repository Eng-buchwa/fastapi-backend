from fastapi import FastAPI
from core.database import Base, engine
from routers import users

app = FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(users.router)



@app.get("/")
def read_root():
    return {"message": "API running"}