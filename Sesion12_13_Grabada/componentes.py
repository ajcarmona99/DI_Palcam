from PySide6.QtWidgets import QPushButton


class BotonPersonalizado(QPushButton):
    def __init__(self, texto, color):
        super().__init__(texto)
        self.setMinimumHeight(35)

        self.setStyleSheet(f"""
            QPushButton{{
                background-color: {color};
                color: white;
                border-radius: 5px;
                padding: 8px;
                font-weight: bold;
            }}
        """)
