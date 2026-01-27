from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware

from src.api.api_router import api_router
from src.api.chat_router import router as chat_router
from src.config import settings

app = FastAPI(
    title="Todo Web Application API",
    description="REST API for Todo Management Application",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security middleware
if settings.HTTPS_REDIRECT and not settings.DEBUG:
    app.add_middleware(HTTPSRedirectMiddleware)

# Trusted host middleware for production
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.ALLOWED_HOSTS
)

# Include API router
app.include_router(api_router, prefix=settings.API_V1_STR)

# Include chat router (the chat_router already has its own "/chat" prefix)
app.include_router(chat_router, prefix=settings.API_V1_STR, tags=["chat"])

@app.get("/")
async def root():
    return {"message": "Todo Web Application API", "version": "0.1.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info" if settings.DEBUG else "warning"
    )