from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

from routes.ingest import router as ingest_router
from routes.analytics import router as analytics_router

app = FastAPI(
    title="NIIT Data Analytics Dashboard",
    description="Full Stack Data Ingestion and Analytics System",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to NIIT Data Analytics Dashboard",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


app.include_router(ingest_router)
app.include_router(analytics_router)
