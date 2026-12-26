from app.routes import user_routes
from app.routes import auth_routes
from app.routes import chat_routes
from app.routes import token_routes
from app.routes import health_routes
from app.routes import usage_routes
from app.routes import transformer_routes
from app.routes import document_routes
from app.routes import evaluation_routes

from fastapi import FastAPI

app = FastAPI(title="AI Tutor",description="AI Tutor - Generative AI and AI Platform Engineering PBL Project",version="1.0.0")

app.include_router(health_routes.router)
app.include_router(user_routes.router)
app.include_router(auth_routes.router)
app.include_router(chat_routes.router)
app.include_router(token_routes.router)
app.include_router(usage_routes.router)
app.include_router(transformer_routes.router)
app.include_router(document_routes.router)
app.include_router(evaluation_routes.router)

@app.get("/",tags=["Home"],summary="Welcome to AI Tutor",description="Displays the welcome message of the AI Tutor application.")
def home():
    return {"success": True,"message": "Welcome to AI Tutor Backend"}