# Routers package
from .user import router as user_router
from .posts import router as posts_router

__all__ = ["user_router", "posts_router"]