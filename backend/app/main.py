from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.models.incident import IncidentInput
from app.agents.workflow import run_agents

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/generate-plan")
def generate_plan(data: IncidentInput):
    return run_agents(data.model_dump())
