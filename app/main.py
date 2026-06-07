from dotenv import load_dotenv
load_dotenv(override=True)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.generate import router as generate_router
from app.routes.suggest import router as suggest_router
from app.routes.post import router as post_router

app = FastAPI(title="Parallel Social Media AI Agent")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generate_router, prefix="/api")
app.include_router(suggest_router, prefix="/api")
app.include_router(post_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Welcome to ChainCast API"}
