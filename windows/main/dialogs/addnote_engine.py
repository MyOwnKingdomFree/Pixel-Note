from PySide6.QtCore import QObject
from pathlib import Path
import json

class AddNoteEngine(QObject):
    def __init__(self, title, text, parent=None):
        super().__init__(parent)

        BASE_DIR = Path(__file__).resolve().parents[3]
        path_data = BASE_DIR / "notes" / "notes.json"
        with open(path_data, "r") as f:
            content = json.load(f)

        self.notes = content["notes"]

        new_note = {
            "title":title,
            "content":text
        }
        self.notes.append(new_note)

        with open(path_data, "w") as f:
            json.dump(content,f, indent=4)
        
            
        
        