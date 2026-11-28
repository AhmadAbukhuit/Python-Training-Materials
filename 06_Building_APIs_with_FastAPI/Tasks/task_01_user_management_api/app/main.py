"""FastAPI application entry point."""

from fastapi import FastAPI, status  # noqa: F401

# Step 6.1: Import `router` from `controllers.controller`

# Step 6.2: Initialize `app = FastAPI(...)`

# Step 6.3: Register `router` with prefix="/api" and tags=["API Endpoints"]

# Step 6.4: Add GET /health endpoint returning {"status": "healthy", "service": "fleet-api", "version": "1.0.0"}
