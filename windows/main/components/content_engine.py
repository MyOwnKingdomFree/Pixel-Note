from PySide6.QtCore import QObject
from pathlib import Path
import json


class ContentEngine(QObject):
    def __init__(self, parent=None):
        super().__init__(parent)


    def get_notes(self):
        BASE_DIR = Path(__file__).resolve().parents[3]
        path_data = BASE_DIR / "notes" / "notes.json"
        with open(path_data, "r") as f:
            content = json.load(f)

        return {
            "content":content
        }

        