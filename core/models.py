from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class Note:

    subject: str
    display_subject: str

    icon: str
    color: str

    code: str

    topic: str

    filename: str

    path: Path

    @property
    def display_name(self):
        return self.topic

    @property
    def title(self):
        return f"{self.display_subject} • {self.topic}"