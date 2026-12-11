from pathlib import Path

from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QApplication

from app.diary_app import DiaryApp
from app.reminders_app import RemindersApp

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Interfaz principal")

        self.file_txt = Path("data/notes.txt")
        self.file_txt.parent.mkdir(parents=True, exist_ok=True)

        self.file_json = Path("data/remiders.json")
        self.file_json.parent.mkdir(parents=True, exist_ok=True)

        layout = QVBoxLayout()

        remiders_btn = QPushButton("Abrir Gestor de Recordatorios")
        remiders_btn.clicked.connect(self.open_reminders)
        diary_btn = QPushButton("Abrir Diario Personal")
        diary_btn.clicked.connect(self.open_diary)

        layout.addWidget(remiders_btn)
        layout.addWidget(diary_btn)

        self.setLayout(layout)

    def open_reminders(self):
        self.reminders_windows = RemindersApp(self.file_json)
        self.reminders_windows.show()

    def open_diary(self):
        self.diary_window = DiaryApp(self.file_txt)
        self.diary_window.show()

if __name__ == "__main__":
    app = QApplication()
    interfaz = MainWindow()
    interfaz.show()
    app.exec()