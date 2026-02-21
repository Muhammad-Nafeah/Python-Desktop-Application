from PySide6.QtWidgets import QWidget, QLineEdit, QMessageBox
from ui.login_page import Ui_login_form  # Your login UI file

class LoginForm(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_login_form()
        self.ui.setupUi(self)

        self.setWindowTitle("Login")

        # Hide password text
        self.ui.lineEditPassword.setEchoMode(QLineEdit.Password)

        # Connect login button
        self.ui.btnlogin.clicked.connect(self.check_credentials)

    def check_credentials(self):
        username = self.ui.lineEditUsername.text().strip()
        password = self.ui.lineEditPassword.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Input Error", "Please enter both username and password.")
            return

        from database.connection import get_cursor
        conn, cursor = get_cursor()
        cursor.execute(
            "SELECT [Role] FROM Users WHERE Username = ? AND [Password] = ?",
            (username, password)
        )
        result = cursor.fetchone()
        conn.close()

        if result:
            role = result[0]
            self.open_main_window(role)
        else:
            QMessageBox.warning(self, "Login Failed", "Invalid username or password.")

    def open_main_window(self, user_role):
        from forms.mainwindow_form import MainWindowForm
        self.main_window = MainWindowForm(user_role=user_role)
        self.main_window.show()
        self.close()
