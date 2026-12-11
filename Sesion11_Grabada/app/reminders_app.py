import json
from pathlib import Path

from PySide6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QListView, QListWidget, QApplication


class RemindersApp(QWidget):
    def __init__(self, file_path):
        super().__init__()
        self.file_path = file_path

        self.layout = QVBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Escribe un recordatorio")

        self.add_btn = QPushButton("Añadir un recordatorio")
        self.add_btn.clicked.connect(self.add_reminder)
        self.save_btn = QPushButton("Guardar recordatorios")
        self.save_btn.clicked.connect(self.save_reminders)

        self.list = QListWidget()

        self.layout.addWidget(self.input)
        self.layout.addWidget(self.add_btn)
        self.layout.addWidget(self.list)
        self.layout.addWidget(self.save_btn)

        self.setLayout(self.layout)

    def add_reminder(self):
        text = self.input.text()

        if text:
            self.list.addItem(text)
            self.input.clear()

    def save_reminders(self):

        reminders = []

        for i in range(self.list.count()):
            reminders.append(self.list.item(i).text())

        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(reminders, f, indent=4)


