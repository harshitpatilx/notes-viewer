from dataclasses import dataclass, field
from core.models import Note


@dataclass(slots=True)
class AppState:
    current_note: Note | None = None

    current_page: int = 0
    total_pages: int = 0

    zoom: float = 1.0

    rendered_pages: dict = field(default_factory=dict)

    pdf_document = None

    is_loading: bool = False