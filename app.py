import os
import sys
from PySide6.QtWidgets import QApplication

from windows.main.main import Main

if __name__ == "__main__":
    app = QApplication(sys.argv)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    qss_path = os.path.join(base_dir, "static", "qss", "light-styles.qss")

    try:
        with open(qss_path, "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        print(f"Warning: Can't charge {qss_path}")
    main = Main()
    main.show()
    sys.exit(app.exec())