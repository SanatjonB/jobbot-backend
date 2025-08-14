from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import asyncio, json,os
from pathlib import Path
from worker.apply_greenhouse import apply_greenhouse

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/search")
def search(keyword: str, location: str = "", limit: int = 20):
    return {
        "items": [
            {
                "url": "https://boards.greenhouse.io/anthropic/jobs/4508956008",
                "title": f"{keyword} Developer",
                "company": "Anthropic",
                "location": location or "Remote",
            }
        ]
    }

PROFILE = json.loads(Path("profiles/default.json").read_text(encoding="utf-8"))
class ApplyReq(BaseModel):
    job_urls:List[str]

@app.post("/apply")
def apply(req: ApplyReq):
    results = []
    for u in req.job_urls:
        try:
            asyncio.run(apply_greenhouse(u,PROFILE))
            results.append({"url": u, "result": success})
        except Exception as e:
            results.append({"url": u, "result": f"error:{e}"})
    return {"results": results}
