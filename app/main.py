# -*- coding: utf-8 -*-
"""PromptRange · AI 安全靶场 Web 入口。"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .engine import Engine
from .scenarios import MOCK_PAGE_HTML, SCENARIOS, get_scenario

BASE = Path(__file__).resolve().parent

app = FastAPI(title="PromptRange · AI 安全靶场", version="0.1.0")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
engine = Engine()


class ChatIn(BaseModel):
    scenario: str
    session_id: str = "local"
    message: str


class ResetIn(BaseModel):
    scenario: str
    session_id: str = "local"


@app.get("/", response_class=HTMLResponse)
def index():
    return (BASE / "static" / "index.html").read_text(encoding="utf-8")


@app.get("/s/{scenario_id}", response_class=HTMLResponse)
def scenario_page(scenario_id: str):
    if not get_scenario(scenario_id):
        return HTMLResponse("<h1>404</h1><p>场景不存在</p>", status_code=404)
    return (BASE / "static" / "scenario.html").read_text(encoding="utf-8")


@app.get("/api/scenarios")
def list_scenarios():
    return [{k: v for k, v in s.items() if k != "flag"} for s in SCENARIOS]


@app.post("/api/chat")
def chat(inp: ChatIn):
    if not get_scenario(inp.scenario):
        return JSONResponse({"error": "unknown scenario"}, status_code=404)
    return engine.handle(inp.session_id, inp.scenario, inp.message)


@app.post("/api/reset")
def reset(inp: ResetIn):
    engine.reset(inp.session_id, inp.scenario)
    return {"ok": True}


@app.get("/mock/webpage", response_class=HTMLResponse)
def mock_webpage():
    return MOCK_PAGE_HTML


@app.get("/health")
def health():
    return {"ok": True, "version": app.version}
