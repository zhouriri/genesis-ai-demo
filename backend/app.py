from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from data import (
    platform_stats,
    strategy_list,
    strategy_detail,
    holdings,
    activity_feed,
    session_key_payload,
    restricted_regions,
)

app = FastAPI(title="Genesis AI Backend", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"]
    ,allow_headers=["*"],
)


class SessionKeyRequest(BaseModel):
    alias: str
    limit: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/stats")
def stats():
    return platform_stats()


@app.get("/strategies")
def strategies(source: str | None = None, risk: str | None = None):
    items = strategy_list()
    if source:
        items = [s for s in items if s["source"] == source]
    if risk:
        items = [s for s in items if s["risk"] == risk]
    return {"items": items, "total": len(items)}


@app.get("/strategies/{strategy_id}")
def strategy(strategy_id: str):
    detail = strategy_detail(strategy_id)
    if not detail:
        raise HTTPException(status_code=404, detail="Strategy not found")
    return detail


@app.get("/portfolio/holdings")
def portfolio_holdings():
    return {"items": holdings()}


@app.get("/portfolio/activity")
def portfolio_activity():
    return {"items": activity_feed()}


@app.post("/session-keys")
def create_session_key(payload: SessionKeyRequest):
    return session_key_payload(payload.alias, payload.limit)


@app.get("/compliance/geo-block")
def compliance_geo():
    return {"restricted_regions": restricted_regions()}
