"""Vercel-compatible FastAPI entry point for JARVIS2.

This endpoint intentionally exposes only deployment health/status. The actual
JARVIS desktop runtime and its paired-device dashboard must run on the user's
computer; they are not started inside a Vercel serverless function.
"""
from fastapi import FastAPI

app = FastAPI(
    title="JARVIS2 API",
    description="Minimal serverless entry point for deployment verification.",
    version="1.0.0",
)


@app.get("/", tags=["system"])
async def root():
    return {
        "ok": True,
        "service": "JARVIS2 API",
        "status": "online",
        "runtime": "vercel-serverless",
        "desktop_agent_required": True,
    }


@app.get("/health", tags=["system"])
async def health():
    return {"ok": True, "status": "healthy"}
