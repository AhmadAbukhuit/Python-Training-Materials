"""FastAPI application entry point."""

from fastapi import FastAPI, status

from controllers.controller import router

app = FastAPI(
    title="Fleet Management API",
    description="A modern backend API for managing network infrastructure and devices.",
    version="1.0.0",
)

app.include_router(router, prefix="/api", tags=["API Endpoints"])


@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    """Health check endpoint used by load balancers and container orchestrators."""
    return {"status": "healthy", "service": "fleet-api", "version": "1.0.0"}
