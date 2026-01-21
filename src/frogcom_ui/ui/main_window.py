from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QTreeView, QFileSystemModel,
    QPlainTextEdit, QLineEdit, QLabel,
    QHBoxLayout, QMessageBox
)
from PySide6.QtCore import Qt, QDir
from PySide6.QtGui import QFont
from frogcom_ui.api import send_files, send_prompt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("frogcom 🐸")
        self.resize(900, 800)

        root_path = QDir.rootPath()

        self.model = QFileSystemModel()
        self.model.setRootPath(root_path)
        self.model.setFilter(QDir.AllEntries | QDir.NoDotAndDotDot)

        self.tree = QTreeView()
        self.tree.setModel(self.model)
        self.tree.setRootIndex(self.model.index(root_path))
        self.tree.setSelectionMode(QTreeView.MultiSelection)
        self.tree.setHeaderHidden(False)
        self.tree.setColumnWidth(0, 400) # Установим ширину колонки "Name"

        # Промпт
        self.filename_input = QLineEdit("prompt.prompt")
        self.filename_input.setPlaceholderText("Имя файла (prompt.prompt)")

        self.code_edit = QPlainTextEdit()
        self.code_edit.setPlaceholderText("Вставь код сюда…")
        self.code_edit.setMinimumHeight(200)
        font = QFont("JetBrains Mono")
        font.setPointSize(11)
        self.code_edit.setFont(font)

        send_prompt_btn = QPushButton("📨 Отправить код")
        send_prompt_btn.clicked.connect(self.send_prompt)

        code_layout = QVBoxLayout()
        code_layout.addWidget(QLabel("Prompt / Inline code"))
        code_layout.addWidget(self.filename_input)
        code_layout.addWidget(self.code_edit)
        code_layout.addWidget(send_prompt_btn)

        btn = QPushButton("🚀 Отправить на анализ")
        btn.clicked.connect(self.process_files)

        layout = QVBoxLayout()
        layout.addWidget(self.tree)
        layout.addWidget(btn)
        layout.addLayout(code_layout)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def process_files(self):
        indexes = self.tree.selectionModel().selectedIndexes()
        paths = set(self.model.filePath(i) for i in indexes if i.column() == 0)

        files = [p for p in paths if not self.model.isDir(self.model.index(p))]

        if not files:
            QMessageBox.warning(self, "frogcom", "Файлы не выбраны")
            return

        result = send_files(files)
        QMessageBox.information(self, "frogcom", f"Готово!\n{result}")

    def send_prompt(self):
        code = self.code_edit.toPlainText().strip()
        filename = self.filename_input.text().strip()

        if not code:
            QMessageBox.warning(self, "frogcom", "Код пустой")
            return

        if not filename:
            filename = "prompt.prompt"

        try:
            result = send_prompt(code, filename)
            QMessageBox.information(self, "frogcom", str(result))
        except Exception as e:
            QMessageBox.critical(self, "frogcom", str(e))
