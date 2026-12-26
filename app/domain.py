from dataclasses import dataclass
from datetime import datetime


@dataclass
class Process:
    id: str
    name: str
    owner: str
    status: str = "ativo"
    created_at: datetime | None = None
