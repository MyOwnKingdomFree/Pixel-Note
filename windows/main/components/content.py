from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QVBoxLayout, QWidget, QLabel, QPushButton,QHBoxLayout
from windows.main.components.content_engine import ContentEngine
from windows.main.dialogs.addnote import AddNoteDialog

class Content(QWidget):
    def __init__(self):
        super().__init__()

        self.setObjectName("content")

        self.main_layout = QVBoxLayout(self)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        
        self.add_note = QPushButton(self)
        self.add_note.setFixedSize(80, 80)
        self.add_note.setIcon(QIcon("static/assets/add-note.svg"))

        self.add_note.clicked.connect(self.add_note_dialog)
        self.get_notes()

    def add_note_dialog(self, event):
        dialog = AddNoteDialog(self)
        dialog.exec()
        
        
    def resizeEvent(self, event):
        super().resizeEvent(event)

        margin = 20

        self.add_note.move(
            self.width() - self.add_note.width() - margin,
            self.height() - self.add_note.height() - margin
        )

    def get_notes(self):
        engine = ContentEngine(self).get_notes()
        
        notes = engine["content"]["notes"]

        big_note_container = QWidget()
        big_note_layout = QHBoxLayout(big_note_container)
        big_note_layout.setSpacing(20)
        for note in notes:

            
            note_container = QWidget()
            note_container.setFixedSize(100,100)
            note_container.setObjectName('note-container')
            note_layout = QVBoxLayout(note_container)
            
            
            note_layout.addWidget(QLabel(note["title"]), alignment= Qt.AlignmentFlag.AlignCenter)
            big_note_layout.addWidget(note_container)

        self.main_layout.addWidget(big_note_container)
        
       
        self.main_layout.addStretch()

            