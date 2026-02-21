from PySide6.QtWidgets import QMainWindow
from ui.main_window_dashboard import Ui_MainWindow 
from PySide6.QtWidgets import QGraphicsDropShadowEffect
from PySide6.QtGui import QColor


class MainWindowForm(QMainWindow):
    def __init__(self, user_role=None): 
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.setWindowTitle(f"Hospital Management System - {user_role}")


        # apply real drop shadows to each “card” label
        for name in ('labelDoctor', 'labelPatient', 'labelAppointment', 'labelbilling'):
            card = getattr(self.ui, name)
            shadow = QGraphicsDropShadowEffect(card)
            shadow.setBlurRadius(20)
            shadow.setXOffset(0)
            shadow.setYOffset(4)
            shadow.setColor(QColor(0, 0, 0, 80))
            card.setGraphicsEffect(shadow)


        self.setWindowTitle("Hospital Management System")
        self.resize(600, 400)

        # Connect buttons to their respective windows
        self.ui.btnDoctor.clicked.connect(self.open_doctors_window)
        self.ui.btnPatient.clicked.connect(self.open_patients_window)
        self.ui.btnAppointment.clicked.connect(self.open_appointments_window)
        self.ui.btnBilling.clicked.connect(self.open_billing_window)
        self.ui.btnlogout.clicked.connect(self.logout)

    def open_doctors_window(self):
        from forms.doctors_form import DoctorsWindow  # delayed import to avoid circular import
        self.doctors_window = DoctorsWindow()
        self.doctors_window.show()

    def open_patients_window(self):
        from forms.patients_form import PatientsWindow  # delayed import to avoid circular import
        self.patients_window = PatientsWindow()
        self.patients_window.show()

    def open_appointments_window(self):
        from forms.appointments_form import AppointmentWindow  # delayed import to avoid circular import
        self.appointments_window = AppointmentWindow()
        self.appointments_window.show()

    def open_billing_window(self):
        from forms.billing_form import BillingForm  # delayed import to avoid circular import
        self.billing_window = BillingForm()
        self.billing_window.show()

    def logout(self):
        from forms.login_form import LoginForm  # delayed import to avoid circular import
        self.login = LoginForm()
        self.login.show()
        self.close()
