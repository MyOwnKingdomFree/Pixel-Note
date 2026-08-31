from PySide6.QtCore import Qt
from PySide6.QtGui import QTextBlock
from PySide6.QtWidgets import QDialog, QLabel, QLineEdit, QPushButton, QTextEdit, QVBoxLayout

from windows.main.dialogs.addnote_engine import AddNoteEngine

class AddNoteDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.resize(500,500)
        self.setObjectName("add-note-dialog")
        self.main_layout = QVBoxLayout(self)
        label = QLabel("New Note")
        label.setStyleSheet("""
            font-size: 20px;
            font-weight:900;
            
            """)

        note_title_label = QLabel("Note Title:")
        note_title_label.setObjectName('label-text')
        note_text_label = QLabel("Note Title:")
        note_text_label.setObjectName('label-text')
        note_title_input = QLineEdit()
        note_title_input.setObjectName('input')
        note_text_input = QTextEdit()
        note_text_input.setObjectName('text-area')

        note_btn = QPushButton("Add")
        note_btn.setObjectName('btn')
        note_btn.setFixedSize(100,50)
        note_btn.setCursor(Qt.CursorShape.PointingHandCursor)

        
        


        
        
        
        self.main_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignCenter)
        self.main_layout.addWidget(note_title_label)
        self.main_layout.addWidget(note_title_input)
        self.main_layout.addWidget(note_text_label)
        self.main_layout.addWidget(note_text_input)
        self.main_layout.addWidget(note_btn, alignment=Qt.AlignmentFlag.AlignRight)

        note_btn.clicked.connect(lambda: self.add_note(note_title_input.text(), note_text_input.toPlainText()))
        
    def add_note(self, title, content):
        engine = AddNoteEngine(title, content, self)
        self.close()
        