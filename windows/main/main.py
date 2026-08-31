from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QWidget, QVBoxLayout

from windows.main.components.content import Content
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
        content = Content()
        container = QWidget()
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(10, 10, 10, 10)
        container_layout.addWidget(content)
        
        self.layout_main.addWidget(sidebar, 1)
        self.layout_main.setContentsMargins(0,0,0,0)
        self.layout_main.addWidget(container)
      
        
        