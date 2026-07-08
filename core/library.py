from pathlib import Path

from config import NOTES_DIR
from core.parser import parse_filename
from core.models import Note

class Library:

    SUBJECTS = {
        "Maths": {
            "display": "Mathematics",
            "icon": "📘",
            "color": "#2563EB"
        },

        "Physics": {
            "display": "Physics",
            "icon": "⚛",
            "color": "#F97316"
        },

        "Chemistry": {
            "display": "Chemistry",
            "icon": "🧪",
            "color": "#16A34A"
        }
    }

    def load_notes(self):

        notes = []

        for subject, info in self.SUBJECTS.items():

            folder = NOTES_DIR / subject

            if not folder.exists():
                continue

            for pdf in sorted(folder.glob("*.pdf")):

                parsed = parse_filename(pdf)

                if parsed is None:
                    continue

                notes.append(
                    Note(
                        subject=subject,
                        display_subject=info["display"],
                        icon=info["icon"],
                        color=info["color"],
                        code=parsed["code"],
                        topic=parsed["topic"],
                        display_name=parsed["topic"],
                        filename=pdf.name,
                        path=pdf,
                    )
                )

        return notes