# login.py
import sys
from PyQt6.QtWidgets import (
    QApplication, QDialog, QLabel, QLineEdit, QComboBox, QPushButton,
    QVBoxLayout, QHBoxLayout, QFrame, QMessageBox
)
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt
from dashboard_qt import Dashboard

# -------------------------
# In-memory user database
# -------------------------
users_db = {
    "user": "user123",
    "admin": "admin123"
}

# -------------------------
# Theme definitions
# -------------------------
dark_theme = {
    "bg": "#121212",
    "fg": "white",
    "purple": "#ba8dff",
    "entry_bg": "#262626",
    "entry_fg": "white",
    "button_bg": "#ba8dff",
    "button_fg": "black",
}

current_theme = dark_theme


class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Libris Core Login")
        self.setFixedSize(700, 550)
        self.setStyleSheet(f"background-color: {current_theme['bg']}; color: {current_theme['fg']};")
        self._setup_ui()
        self.dashboard = None  # Initialize to avoid reference issues

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Top frame with logo
        top_frame = QFrame()
        top_frame.setFixedHeight(180)
        top_frame.setStyleSheet(f"background-color: {current_theme['bg']};")
        top_layout = QVBoxLayout(top_frame)

        # Logo
        try:
            pixmap = QPixmap("Libris_core_logo.png").scaled(120, 120, Qt.AspectRatioMode.KeepAspectRatio)
            logo_label = QLabel()
            logo_label.setPixmap(pixmap)
        except Exception as e:
            print(f"Logo load error: {e}")
            logo_label = QLabel("Libris Core")
            logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            logo_label.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
            logo_label.setStyleSheet(f"color: {current_theme['purple']};")
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        top_layout.addWidget(logo_label, alignment=Qt.AlignmentFlag.AlignCenter)

        welcome_label = QLabel("WELCOME BACK")
        welcome_label.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        welcome_label.setStyleSheet(f"color: {current_theme['fg']};")
        welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        top_layout.addWidget(welcome_label)

        sign_in_label = QLabel("Sign in to Libris Core")
        sign_in_label.setFont(QFont("Segoe UI", 10))
        sign_in_label.setStyleSheet("color: #b0b0b0;")
        sign_in_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        top_layout.addWidget(sign_in_label)

        main_layout.addWidget(top_frame)

        # Main content frame
        content_frame = QFrame()
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(40, 10, 40, 10)

        # Account Type
        account_type_label = QLabel("Account Type")
        account_type_label.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        account_type_label.setStyleSheet(f"color: {current_theme['fg']};")
        content_layout.addWidget(account_type_label)

        self.account_type_combo = QComboBox()
        self.account_type_combo.addItems(["User", "Admin"])
        self.account_type_combo.setCurrentText("User")
        self.account_type_combo.setFont(QFont("Segoe UI", 12))
        content_layout.addWidget(self.account_type_combo)

        # Username
        username_label = QLabel("Username")
        username_label.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        username_label.setStyleSheet(f"color: {current_theme['fg']};")
        content_layout.addWidget(username_label)

        self.username_entry = QLineEdit()
        self.username_entry.setPlaceholderText("Enter your username")
        self.username_entry.setFont(QFont("Segoe UI", 12))
        self.username_entry.setStyleSheet(
            f"background-color: {current_theme['entry_bg']}; color: {current_theme['entry_fg']}; padding: 8px; border-radius: 4px;")
        content_layout.addWidget(self.username_entry)

        # Password
        password_label = QLabel("Password")
        password_label.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        password_label.setStyleSheet(f"color: {current_theme['fg']};")
        content_layout.addWidget(password_label)

        pass_layout = QHBoxLayout()
        self.password_entry = QLineEdit()
        self.password_entry.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_entry.setPlaceholderText("Enter your password")
        self.password_entry.setFont(QFont("Segoe UI", 12))
        self.password_entry.setStyleSheet(
            f"background-color: {current_theme['entry_bg']}; color: {current_theme['entry_fg']}; padding: 8px; border-radius: 4px;")
        pass_layout.addWidget(self.password_entry)

        self.eye_button = QPushButton("👁")
        self.eye_button.setFixedWidth(40)
        self.eye_button.setStyleSheet(
            f"background-color: {current_theme['entry_bg']}; color: {current_theme['fg']}; border: none; border-radius: 4px;")
        self.eye_button.clicked.connect(self.toggle_password)
        pass_layout.addWidget(self.eye_button)

        content_layout.addLayout(pass_layout)

        # Sign In button
        sign_in_button = QPushButton("Sign In")
        sign_in_button.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        sign_in_button.setStyleSheet(f"""
            background-color: {current_theme['button_bg']}; 
            color: {current_theme['button_fg']}; 
            padding: 12px; 
            border-radius: 6px;
            border: none;
        """)
        sign_in_button.clicked.connect(self.sign_in)
        content_layout.addWidget(sign_in_button)

        main_layout.addWidget(content_frame)

    def toggle_password(self):
        if self.password_entry.echoMode() == QLineEdit.EchoMode.Password:
            self.password_entry.setEchoMode(QLineEdit.EchoMode.Normal)
            self.eye_button.setText("👁‍🗨")
        else:
            self.password_entry.setEchoMode(QLineEdit.EchoMode.Password)
            self.eye_button.setText("👁")

    def sign_in(self):
        username = self.username_entry.text().strip()
        password = self.password_entry.text().strip()
        account_type = self.account_type_combo.currentText()

        if username in users_db and users_db[username] == password:
            if (account_type == "Admin" and username == "admin") or (account_type == "User" and username != "admin"):
                QMessageBox.information(self, "Success", f"Welcome back, {username}!")
                self.accept()
                self.launch_dashboard(account_type, username)
            else:
                QMessageBox.warning(self, "Error", "Account type and username mismatch.")
        else:
            QMessageBox.warning(self, "Error", "Invalid username or password.")

    def launch_dashboard(self, account_type, username):
        # IMPORTANT: Keep reference to dashboard to prevent garbage collection
        self.dashboard = Dashboard(account_type=account_type, username=username)
        self.dashboard.show()


# -------------------------
# Run the login
# -------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    login = LoginDialog()

    # Keep the application alive
    if login.exec() == QDialog.DialogCode.Accepted:
        # The dashboard will be shown from launch_dashboard method
        sys.exit(app.exec())
    else:
        sys.exit(0)