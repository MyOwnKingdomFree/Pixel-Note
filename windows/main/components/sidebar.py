from PySide6.QtCore import Qt
from PySide6.QtWidgets import QVBoxLayout, QWidget, QLabel

class SideBar(QWidget):
    def __init__(self):
        super().__init__() 

        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedWidth(300)
        self.setObjectName("sidebar")
        self.layout_main = QVBoxLayout(self) 
        self.layout_main.setContentsMargins(0,0,0,0)
        self.layout_main.setSpacing(0)
        self.options = ["My Notes", "Settings"]

        for option in self.options:
            label = QLabel(option)
            label.setFixedWidth(300)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.layout_main.addWidget(label, alignment=Qt.AlignmentFlag.AlignCenter)

        self.layout_main.addStretch()
        