# main.py - UPDATED VERSION
import sys
from PyQt6.QtWidgets import QApplication
from login_qt import LoginDialog
from dashboard_qt import Dashboard


def main():
    app = QApplication(sys.argv)

    # Show login dialog
    login = LoginDialog()
    if login.exec() == LoginDialog.DialogCode.Accepted:
        # Get user info
        username = login.username_entry.text()
        account_type = login.account_type_combo.currentText()

        # Create dashboard with username
        dashboard = Dashboard(account_type=account_type, username=username)
        dashboard.show()
        sys.exit(app.exec())
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()