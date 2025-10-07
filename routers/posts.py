from fastapi import HTTPException, APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from schema import Posts, Users
from models import PostCreate, PostResponse

router = APIRouter(prefix="/posts", tags=["posts"])

@router.post("/create", response_model=PostResponse)
def postCreate(post: PostCreate, db: Session = Depends(get_db)):
    userExists = db.query(Users).filter(Users.id == post.userId).first()
    if userExists is None:
        raise HTTPException(status_code=400, detail="User not found")

    post_add = Posts(
        title=post.title,
        description=post.description,
        userId=post.userId
    )
    db.add(post_add)
    db.commit()
    db.refresh(post_add)
    
    return post_add

@router.get("/{post_id}", response_model=PostResponse)
def get_post(post_id: str, db: Session = Depends(get_db)):
    post = db.query(Posts).filter(Posts.id == post_id).first()
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.get("/", response_model=list[PostResponse])
def get_all_posts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    posts = db.query(Posts).offset(skip).limit(limit).all()
    return posts

@router.get("/user/{user_id}", response_model=list[PostResponse])
def get_posts_by_user(user_id: str, db: Session = Depends(get_db)):
    user = db.query(Users).filter(Users.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    posts = db.query(Posts).filter(Posts.userId == user_id).all()
    return posts

@router.put("/{post_id}", response_model=PostResponse)
def update_post(post_id: str, post: PostCreate, db: Session = Depends(get_db)):
    db_post = db.query(Posts).filter(Posts.id == post_id).first()
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    db_post.title = post.title
    db_post.description = post.description
    db.commit()
    db.refresh(db_post) 
    return db_post

@router.delete("/{post_id}")
def delete_post(post_id: str, db: Session = Depends(get_db)):
    db_post = db.query(Posts).filter(Posts.id == post_id).first()
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    db.delete(db_post)
    db.commit()
    return {"message": "Post deleted successfully"}