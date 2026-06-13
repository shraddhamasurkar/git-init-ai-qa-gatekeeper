# Copilot: Create a FastAPI app entrypoint that includes routers from app.api.routes.
# Provide a minimal app with title "AI QA Gatekeeper" and include CORS middleware allowing all origins for demo.
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router as api_router

app = FastAPI(title="AI QA Gatekeeper")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")
