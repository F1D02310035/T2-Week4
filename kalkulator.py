# Nama: Alysa Meliana
# NIM: F1D02310035
# Kelas: Informatika-D

import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QLineEdit, QPushButton, QLabel, QComboBox, QMessageBox
)
from PyQt5.QtCore import Qt


class Kalkulator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kalkulator")
        self.setFixedSize(300, 350)  

        self.input1 = QLineEdit()
        self.input1.setPlaceholderText("Angka pertama")

        self.input2 = QLineEdit()
        self.input2.setPlaceholderText("Angka kedua")

        self.operasi = QComboBox()
        self.operasi.addItems(["+", "-", "×", "÷"])

        self.error = QLabel("")
        self.error.setStyleSheet("color: red")

        self.btn_hitung = QPushButton("Hitung")
        self.btn_clear = QPushButton("Clear")
        self.btn_hitung.setEnabled(False)

        self.hasil = QLabel("Hasil: -")
        self.hasil.setStyleSheet("""
            font-size: 16px;
            font-family: Segoe UI;
            font-weight: normal;
        """)

        layout = QVBoxLayout()
        layout.addWidget(self.input1)
        layout.addWidget(self.operasi)
        layout.addWidget(self.input2)
        layout.addWidget(self.error)
        layout.addWidget(self.btn_hitung)
        layout.addWidget(self.btn_clear)
        layout.addWidget(self.hasil)

        self.setLayout(layout)

        self.setStyleSheet("""
            QWidget {
                background-color: #ffe6f0;
                font-family: Arial;
                font-size: 14px;
            }

            QLineEdit {
                padding: 8px;
                border: 2px solid #ffb6c1;
                border-radius: 8px;
                background-color: white;
            }

            QLineEdit:focus {
                border: 2px solid #ff69b4;
            }

            QPushButton {
                background-color: #ff69b4;
                color: white;
                padding: 8px;
                border-radius: 8px;
            }

            QPushButton:hover {
                background-color: #ff1493;
            }

            QPushButton:disabled {
                background-color: #ffc0cb;
            }

            QLabel {
                margin-top: 5px;
            }
        """)

        self.input1.textChanged.connect(self.validasi)
        self.input2.textChanged.connect(self.validasi)
        self.btn_hitung.clicked.connect(self.hitung)
        self.btn_clear.clicked.connect(self.clear)

    def is_angka(self, text):
        try:
            float(text)
            return True
        except:
            return False

    def validasi(self):
        t1 = self.input1.text()
        t2 = self.input2.text()

        v1 = self.is_angka(t1)
        v2 = self.is_angka(t2)

        self.input1.setStyleSheet(
            "border: 2px solid red;" if t1 and not v1 else ""
        )
        self.input2.setStyleSheet(
            "border: 2px solid red;" if t2 and not v2 else ""
        )

        if v1 and v2:
            self.error.setText("")
            self.btn_hitung.setEnabled(True)
        else:
            self.error.setText("Inputan harus berupa angka!")
            self.btn_hitung.setEnabled(False)

    def hitung(self):
        a = float(self.input1.text())
        b = float(self.input2.text())
        op = self.operasi.currentText()

        if op == "+":
            hasil = a + b
        elif op == "-":
            hasil = a - b
        elif op == "×":
            hasil = a * b
        elif op == "÷":
            hasil = a / b

        if hasil.is_integer():
            hasil = int(hasil)

        self.hasil.setText(f"Hasil: {hasil}")

    def clear(self):
        self.input1.clear()
        self.input2.clear()
        self.hasil.setText("Hasil: -")
        self.error.setText("")
        self.btn_hitung.setEnabled(False)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Return:
            if self.btn_hitung.isEnabled():
                self.hitung()
        elif event.key() == Qt.Key_Escape:
            self.clear()

    def closeEvent(self, event):
        reply = QMessageBox.question(
            self,
            "Konfirmasi",
            "Yakin mau keluar?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Kalkulator()
    window.show()
    sys.exit(app.exec_())