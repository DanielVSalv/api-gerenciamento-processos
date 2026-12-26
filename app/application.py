from uuid import uuid4
from datetime import datetime, timezone
from .domain import Process
from .ports import ProcessRepository


class ProcessService:
    def __init__(self, repository: ProcessRepository):
        self.repository = repository

    def create(self, name: str, owner: str) -> Process:
        process = Process(str(uuid4()), name, owner, created_at=datetime.now(timezone.utc))
        self.repository.add(process)
        return process

    def get(self, process_id: str) -> Process | None:
        return self.repository.get(process_id)

    def list(self) -> list[Process]:
        return self.repository.list()
