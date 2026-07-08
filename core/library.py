from pathlib import Path

from config import NOTES_DIR
from core.parser import parse_filename


class Library:

    SUBJECTS = {
        "Maths": "📘",
        "Physics": "⚛",
        "Chemistry": "🧪"
    }

    def load_notes(self):

        notes = []

        for subject in self.SUBJECTS:

            folder = NOTES_DIR / subject

            if not folder.exists():
                continue

            for pdf in sorted(folder.glob("*.pdf")):

                parsed = parse_filename(pdf)

                if parsed is None:
                    continue

                notes.append({
                    "subject": subject,
                    "icon": self.SUBJECTS[subject],
                    "path": pdf,
                    **parsed
                })

        return notes