# main.py
import sys
from PySide6.QtWidgets import QApplication
from forms.login_form import LoginForm

if __name__ == '__main__':
    app = QApplication(sys.argv)
    login = LoginForm()
    login.show()
    sys.exit(app.exec())

