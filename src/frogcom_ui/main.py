import sys
from PySide6.QtWidgets import QApplication
from frogcom_ui.ui.main_window import MainWindow
from pathlib import Path


def main():
    print("frogcom UI starting")  # ⬅️ для проверки
    app = QApplication(sys.argv)

    qss = Path(__file__).parent / "ui" / "styles.qss"
    app.setStyleSheet(qss.read_text())

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
