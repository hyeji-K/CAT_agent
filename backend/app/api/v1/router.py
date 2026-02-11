from fastapi import APIRouter

api_router = APIRouter()

# Import and include other routers here, e.g.:
# from app.api.v1.endpoints import chat
# api_router.include_router(chat.router, prefix="/chat", tags=["chat"])

@api_router.get("/")
def root():
    return {"message": "Welcome to Cat Agent API v1"}
