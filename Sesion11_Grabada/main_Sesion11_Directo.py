from pathlib import Path

from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QApplication

from app.diary_app_Sesion11_Directo import DiaryApp
from app.reminder_app_Sesion11_Directo import RemindersApp

DATA_DIR = Path(__file__).resolve().parent/"data"
DIARY_PATH = DATA_DIR / "notes.txt"
REMINDERS_PATH = DATA_DIR / "reminders.json"

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Interfaz principal")

        layout = QVBoxLayout()

        remiders_btn = QPushButton("Abrir Gestor de Recordatorios")
        remiders_btn.clicked.connect(self.open_reminders)
        diary_btn = QPushButton("Abrir Diario Personal")
        diary_btn.clicked.connect(self.open_diary)

        layout.addWidget(remiders_btn)
        layout.addWidget(diary_btn)

        self.setLayout(layout)

    def open_reminders(self):
        self.reminders_windows = RemindersApp(REMINDERS_PATH)
        self.reminders_windows.show()

    def open_diary(self):
        self.diary_window = DiaryApp(DIARY_PATH)
        self.diary_window.show()

if __name__ == "__main__":
    app = QApplication()
    interfaz = MainWindow()
    interfaz.show()
    app.exec()