from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QPushButton, QMessageBox, QApplication


class DiaryApp(QWidget):
    def __init__(self, file_path):
        super().__init__()
        self.file_path = file_path

        self.setWindowTitle("Diario personal")

        layout = QVBoxLayout()

        self.text_editor = QTextEdit()
        self.save_buton = QPushButton("Guardar entrada")
        self.save_buton.clicked.connect(self.save_entry)

        layout.addWidget(self.text_editor)
        layout.addWidget(self.save_buton)

        self.setLayout(layout)
        self.load_entry()

    def save_entry(self):

        text = self.text_editor.toPlainText()
        with open(self.file_path, "w", encoding="utf-8") as f:
            f.write(text)

        QMessageBox.information(self, "Guardado", "Entrada del diario guardada")

    def load_entry(self):
        try:
            text = self.file_path.read_text(encoding="utf-8")
        except FileNotFoundError:
            text = ""
        except (OSError, UnicodeError) as error:
            QMessageBox.warning(self, "No se puedo leer el diario", "¡ERROR!")
            credits()

        self.text_editor.setPlainText(text)


