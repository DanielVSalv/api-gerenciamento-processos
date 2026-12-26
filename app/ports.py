from abc import ABC, abstractmethod
from .domain import Process


class ProcessRepository(ABC):
    @abstractmethod
    def add(self, process: Process) -> None: ...

    @abstractmethod
    def get(self, process_id: str) -> Process | None: ...

    @abstractmethod
    def list(self) -> list[Process]: ...
