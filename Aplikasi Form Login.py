import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QCheckBox
)
from PySide6.QtCore import Qt


class LoginForm(QWidget):

    def __init__(self):
        super().__init__()

        # ukuran window seperti contoh
        self.setWindowTitle("Login")
        self.setFixedSize(380, 420)

        self.setup_ui()

    def setup_ui(self):

        # Header LOGIN
        self.title = QLabel("LOGIN")
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setFixedHeight(45)
        self.title.setStyleSheet("""
            background-color:#8e5cc2;
            color:white;
            font-size:16px;
            font-weight:bold;
            border-radius:6px;
        """)

        # Username
        self.label_user = QLabel("Username:")
        self.input_user = QLineEdit()
        self.input_user.setFixedHeight(35)

        # Password
        self.label_pass = QLabel("Password:")
        self.input_pass = QLineEdit()
        self.input_pass.setEchoMode(QLineEdit.Password)
        self.input_pass.setFixedHeight(35)

        # Checkbox
        self.checkbox = QCheckBox("Tampilkan Password")
        self.checkbox.stateChanged.connect(self.toggle_password)

        # Tombol Login
        self.btn_login = QPushButton("Login")
        self.btn_login.setFixedHeight(40)
        self.btn_login.clicked.connect(self.login)

        # Tombol Reset
        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setFixedHeight(40)
        self.btn_reset.clicked.connect(self.reset_form)

        self.btn_login.setStyleSheet("""
            background:#27ae60;
            color:white;
            border-radius:6px;
        """)

        self.btn_reset.setStyleSheet("""
            background:#95a5a6;
            color:white;
            border-radius:6px;
        """)

        # Layout tombol
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)
        btn_layout.addWidget(self.btn_login)
        btn_layout.addWidget(self.btn_reset)

        # Pesan hasil
        self.message = QLabel("")
        self.message.setWordWrap(True)
        self.message.setFixedHeight(60)

        # Layout utama
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(12)

        layout.addWidget(self.title)
        layout.addSpacing(10)
        layout.addWidget(self.label_user)
        layout.addWidget(self.input_user)
        layout.addWidget(self.label_pass)
        layout.addWidget(self.input_pass)
        layout.addWidget(self.checkbox)
        layout.addSpacing(10)
        layout.addLayout(btn_layout)
        layout.addSpacing(10)
        layout.addWidget(self.message)

        self.setLayout(layout)

    def toggle_password(self):

        if self.checkbox.isChecked():
            self.input_pass.setEchoMode(QLineEdit.Normal)
        else:
            self.input_pass.setEchoMode(QLineEdit.Password)

    def login(self):

        username = self.input_user.text()
        password = self.input_pass.text()

        if username == "admin" and password == "12345":

            self.input_user.setStyleSheet("border:2px solid green; padding:5px;")
            self.input_pass.setStyleSheet("border:2px solid green; padding:5px;")

            self.message.setText("Login berhasil! Selamat datang, admin.")
            self.message.setStyleSheet("""
                background:#d4edda;
                color:#155724;
                padding:10px;
                border-left:5px solid green;
                border-radius:6px;
            """)

        else:

            self.input_user.setStyleSheet("border:2px solid red; padding:5px;")
            self.input_pass.setStyleSheet("border:2px solid red; padding:5px;")

            self.message.setText("Login gagal! Username atau password salah.")
            self.message.setStyleSheet("""
                background:#f8d7da;
                color:#721c24;
                padding:10px;
                border-left:5px solid red;
                border-radius:6px;
            """)

    def reset_form(self):

        self.input_user.clear()
        self.input_pass.clear()
        self.message.setText("")
        self.checkbox.setChecked(False)

        self.input_user.setStyleSheet("")
        self.input_pass.setStyleSheet("")


app = QApplication(sys.argv)

window = LoginForm()
window.show()

sys.exit(app.exec())