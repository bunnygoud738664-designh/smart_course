from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware

import database, schemas, scraper, vector_db

app = FastAPI(title="Smart Course API")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB on startup
@app.on_event("startup")
def startup():
    database.init_db()
    # Pre-populate with some data if empty
    db = database.SessionLocal()
    if db.query(database.Course).count() == 0:
        initial_courses = scraper.get_all_courses("")
        for c in initial_courses:
            db_course = database.Course(**c)
            db.add(db_course)
        db.commit()
        # Add to vector DB
        vector_db.add_courses_to_vector_db(initial_courses)
    db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to Smart Course API"}

@app.get("/search", response_model=List[schemas.Course])
def search(
    prompt: Optional[str] = None,
    level: Optional[schemas.SkillLevel] = None,
    budget: Optional[str] = None,
    has_certificate: Optional[bool] = None,
    db: Session = Depends(database.get_db)
):
    # 1. If we have a prompt, use our robust search logic
    all_courses = db.query(database.Course).all()
    if prompt:
        results = vector_db.search_courses(prompt, all_courses)
    else:
        results = all_courses

    # Apply additional filters locally for the demo
    filtered_results = []
    for c in results:
        if level and c.level != level.value:
            continue
        if budget and c.price != budget:
            continue
        if has_certificate is not None and c.has_certificate != has_certificate:
            continue
        filtered_results.append(c)

    return filtered_results

@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = database.User(
        username=user.username,
        email=user.email,
        hashed_password=user.password, # In real app, hash this!
        skill_level=user.skill_level.value
    )
    db.add(db_user)
    try:
        db.commit()
        db.refresh(db_user)
        return db_user
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail="Username or email already exists")

@app.post("/users/{user_id}/save/{course_id}")
def save_course(user_id: int, course_id: int, db: Session = Depends(database.get_db)):
    user = db.query(database.User).filter(database.User.id == user_id).first()
    course = db.query(database.Course).filter(database.Course.id == course_id).first()
    if not user or not course:
        raise HTTPException(status_code=404, detail="User or Course not found")
    
    user.saved_courses.append(course)
    db.commit()
    return {"message": "Course saved successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
