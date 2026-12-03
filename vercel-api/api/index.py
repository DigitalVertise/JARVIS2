"""Minimal Vercel serverless API for JARVIS2 deployment checks.

The desktop assistant and its local-control dashboard remain in the main
application. This isolated API does not attempt to package or run that desktop
runtime inside a serverless function.
"""
from fastapi import FastAPI

app = FastAPI(title="JARVIS2 API", version="1.0.1")


@app.get("/")
async def root():
    return {
        "ok": True,
        "service": "JARVIS2 API",
        "status": "online",
        "desktop_runtime": "separate",
    }


@app.get("/health")
async def health():
    return {"ok": True, "status": "healthy"}
