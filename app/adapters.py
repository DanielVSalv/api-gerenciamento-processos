from .domain import Process
from .ports import ProcessRepository


class InMemoryProcessRepository(ProcessRepository):
    def __init__(self):
        self._items: dict[str, Process] = {}

    def add(self, process: Process) -> None:
        self._items[process.id] = process

    def get(self, process_id: str) -> Process | None:
        return self._items.get(process_id)

    def list(self) -> list[Process]:
        return list(self._items.values())
