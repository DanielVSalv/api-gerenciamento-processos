from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .adapters import InMemoryProcessRepository
from .application import ProcessService

app = FastAPI(title="API de Gerenciamento de Processos", version="1.0.0")
repository = InMemoryProcessRepository()
service = ProcessService(repository)


class ProcessInput(BaseModel):
    name: str = Field(min_length=3, max_length=120)
    owner: str = Field(min_length=3, max_length=120)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/processes", status_code=201)
def create(payload: ProcessInput):
    return service.create(payload.name, payload.owner)


@app.get("/processes")
def list_processes():
    return service.list()


@app.get("/processes/{process_id}")
def get_process(process_id: str):
    process = service.get(process_id)
    if not process:
        raise HTTPException(status_code=404, detail="Processo não encontrado")
    return process
