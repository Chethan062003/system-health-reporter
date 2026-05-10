from dataclasses import dataclass
from typing import List


@dataclass
class SystemReport:
    cpu: str
    memory: str
    disk: str
    processes: List[str]