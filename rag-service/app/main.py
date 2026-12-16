from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.chat import router as chat_router

app = FastAPI(
    title="Portfolio RAG API",
    description="AI-powered assistant for my personal portfolio",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://yash-verma-stack-portfolio.netlify.app",
        "https://personal-portfolio-website-drab-alpha.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



app.include_router(chat_router)


@app.get("/")
async def home():
    return {
        "message": "Portfolio RAG API is running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }