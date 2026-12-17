
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Policy:
    name: str
    min_length: Optional[int] = None
    max_length: Optional[int] = None
    requirements: list[str] = field(default_factory=list)
    forbidden: list[str] = field(default_factory=list)
