from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QDate, QTime
from ui.appointments_form import Ui_AppointmentManagementForm
from database.connection import get_cursor

class AppointmentWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AppointmentManagementForm()
        self.ui.setupUi(self)

        # Setup default values
        self.ui.dateEditDate.setDate(QDate.currentDate())
        self.ui.timeEditTime.setTime(QTime.currentTime())

        # Connect buttons
        self.ui.btnAddAppointment.clicked.connect(self.add_appointment)
        self.ui.btnUpdateAppointment.clicked.connect(self.update_appointment)
        self.ui.btnDeleteAppointment.clicked.connect(self.delete_appointment)
        self.ui.btnClearAppointment.clicked.connect(self.clear_fields)
        self.ui.btnSearchAppointment.clicked.connect(self.search_appointments)

        # Table row click
        self.ui.tableWidgetAppointment.cellClicked.connect(self.on_cell_click)

        # Load dropdowns and data
        self.load_patient_names()
        self.load_doctor_names()
        self.load_appointments()

    def load_patient_names(self):
        conn, cursor = get_cursor()
        cursor.execute("SELECT PatientID, FullName FROM Patients")
        rows = cursor.fetchall()
        conn.close()

        cb = self.ui.comboBoxPatient
        cb.clear()
        cb.addItem("Select Patient", None)
        for pid, name in rows:
            cb.addItem(name, pid)

    def load_doctor_names(self):
        conn, cursor = get_cursor()
        cursor.execute("SELECT DoctorID, FullName FROM Doctors")
        rows = cursor.fetchall()
        conn.close()

        cb = self.ui.comboBoxDoctor
        cb.clear()
        cb.addItem("Select Doctor", None)
        for did, name in rows:
            cb.addItem(name, did)

    def load_appointments(self):
        conn, cursor = get_cursor()
        cursor.execute("""
            SELECT A.AppointmentID, P.FullName, D.FullName, A.AppointmentDate, A.AppointmentTime, A.Status
            FROM Appointments A
            JOIN Patients P ON A.PatientID = P.PatientID
            JOIN Doctors D ON A.DoctorID = D.DoctorID
        """)
        results = cursor.fetchall()
        conn.close()

        table = self.ui.tableWidgetAppointment
        table.setRowCount(0)
        for r, row_data in enumerate(results):
            table.insertRow(r)
            for c, val in enumerate(row_data):
                table.setItem(r, c, QTableWidgetItem(str(val)))

    def get_form_data(self):
        pid = self.ui.comboBoxPatient.currentData()
        did = self.ui.comboBoxDoctor.currentData()
        date = self.ui.dateEditDate.date().toPython()
        time = self.ui.timeEditTime.time().toPython()
        status = self.ui.comboBoxStatus.currentText()
        return pid, did, date, time, status

    def on_cell_click(self, row, _):
        tbl = self.ui.tableWidgetAppointment
        self.ui.comboBoxPatient.setCurrentText(tbl.item(row, 1).text())
        self.ui.comboBoxDoctor.setCurrentText(tbl.item(row, 2).text())
        self.ui.comboBoxStatus.setCurrentText(tbl.item(row, 5).text())

        date = QDate.fromString(tbl.item(row, 3).text(), "yyyy-MM-dd")
        t = QTime.fromString(tbl.item(row, 4).text(), "HH:mm:ss")
        self.ui.dateEditDate.setDate(date if date.isValid() else QDate.currentDate())
        self.ui.timeEditTime.setTime(t if t.isValid() else QTime.currentTime())

    def clear_fields(self):
        self.ui.comboBoxPatient.setCurrentIndex(0)
        self.ui.comboBoxDoctor.setCurrentIndex(0)
        self.ui.comboBoxStatus.setCurrentIndex(0)
        self.ui.dateEditDate.setDate(QDate.currentDate())
        self.ui.timeEditTime.setTime(QTime.currentTime())
        self.ui.lineEditSearchAppointment.clear()

    def add_appointment(self):
        pid, did, date, time, status = self.get_form_data()
        if pid is None or did is None:
            QMessageBox.warning(self, "Validation Error", "Select both a patient and a doctor.")
            return
        conn, cursor = get_cursor()
        cursor.execute(
            """
            INSERT INTO Appointments (PatientID, DoctorID, AppointmentDate, AppointmentTime, Status)
            VALUES (?, ?, ?, ?, ?)
            """, (pid, did, date, time, status)
        )
        conn.commit()
        conn.close()
        QMessageBox.information(self, "Success", "Appointment added.")
        self.load_appointments()
        self.clear_fields()

    def update_appointment(self):
        row = self.ui.tableWidgetAppointment.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Selection Error", "Select an appointment to update.")
            return
        appt_id = self.ui.tableWidgetAppointment.item(row, 0).text()
        pid, did, date, time, status = self.get_form_data()
        if pid is None or did is None:
            QMessageBox.warning(self, "Validation Error", "Select both a patient and a doctor.")
            return
        conn, cursor = get_cursor()
        cursor.execute(
            """
            UPDATE Appointments
            SET PatientID=?, DoctorID=?, AppointmentDate=?, AppointmentTime=?, Status=?
            WHERE AppointmentID=?
            """, (pid, did, date, time, status, appt_id)
        )
        conn.commit()
        conn.close()
        QMessageBox.information(self, "Updated", "Appointment updated successfully.")
        self.load_appointments()
        self.clear_fields()

    def delete_appointment(self):
        row = self.ui.tableWidgetAppointment.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Selection Error", "Select an appointment to delete.")
            return
        appt_id = self.ui.tableWidgetAppointment.item(row, 0).text()
        reply = QMessageBox.question(
            self, "Confirm Delete", "Are you sure?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            conn, cursor = get_cursor()
            cursor.execute("DELETE FROM Appointments WHERE AppointmentID=?", (appt_id,))
            conn.commit()
            conn.close()
            QMessageBox.information(self, "Deleted", "Appointment deleted.")
            self.load_appointments()
            self.clear_fields()

    def search_appointments(self):
        text = self.ui.lineEditSearchAppointment.text().strip()
        if not text:
            self.load_appointments()
            return
        like = f"%{text}%"
        conn, cursor = get_cursor()
        cursor.execute(
            """
            SELECT A.AppointmentID, P.FullName, D.FullName, A.AppointmentDate, A.AppointmentTime, A.Status
            FROM Appointments A
            JOIN Patients P ON A.PatientID=P.PatientID
            JOIN Doctors D ON A.DoctorID=D.DoctorID
            WHERE CAST(A.AppointmentID AS NVARCHAR) LIKE ?
               OR P.FullName LIKE ?
               OR D.FullName LIKE ?
               OR CAST(A.AppointmentDate AS NVARCHAR) LIKE ?
            """, (like, like, like, like)
        )
        results = cursor.fetchall()
        conn.close()
        table = self.ui.tableWidgetAppointment
        table.setRowCount(0)
        for r, row_data in enumerate(results):
            table.insertRow(r)
            for c, val in enumerate(row_data):
                table.setItem(r, c, QTableWidgetItem(str(val)))
