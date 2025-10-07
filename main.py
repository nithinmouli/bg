from fastapi import FastAPI
from db import Base, engine
from routers import user_router, posts_router

app = FastAPI(
    title="Workflow App", 
    description="A FastAPI application with users and posts",
    version="1.0.0"
)

# Include routers
app.include_router(user_router)
app.include_router(posts_router)

# Create database tables
Base.metadata.create_all(bind=engine)

@app.get("/")
async def root():
    return {
        "message": "Welcome to Workflow App API",
        "docs": "/docs",
        "version": "1.0.0"
    }