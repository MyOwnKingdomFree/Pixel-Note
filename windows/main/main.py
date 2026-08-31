from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QWidget

from windows.main.components.sidebar import SideBar

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.resize(800,800)
        self.setWindowTitle("Pixel Note")

        self.central = QWidget()
        self.layout_main = QHBoxLayout(self.central)
        
        self.setCentralWidget(self.central)
        sidebar = SideBar()
      

        self.layout_main.setContentsMargins(0,0,0,0)
        self.layout_main.setSpacing(0)
        self.layout_main.addWidget(sidebar)
        self.layout_main.addStretch()
        
        