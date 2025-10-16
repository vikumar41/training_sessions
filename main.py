from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import and_
from database import SessionLocal, engine
from models import User
import models

app = FastAPI()

app.add_middleware(
   CORSMiddleware,
   allow_origins=["http://localhost:3000"],
   allow_credentials=True,
   allow_methods=["*"],
   allow_headers=["*"],
)

models.Base.metadata.create_all(bind=engine)

class LoginData(BaseModel):
   username: str
   password: str

def get_db():
   db = SessionLocal()
   try:
       yield db
   finally:
       db.close()


@app.post("/login")
def login(login_data: LoginData, db: Session = Depends(get_db)):
  
   user = db.query(User).filter(
       and_(
           User.username == login_data.username,
           User.password == login_data.password
       )
   ).first()
 
   if user:
       return {"message": "Login successful"}
 
   raise HTTPException(status_code=401, detail="Invalid credentials")