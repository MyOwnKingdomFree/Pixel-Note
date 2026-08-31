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
        label = QLabel("Baby")
        label.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, False)
        label.setStyleSheet("background-color: transparent;")
        self.layout_main.addWidget(label)
        
        