from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QDate
from ui.patients_form import Ui_PatientsForm
from database.connection import get_cursor

class PatientsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_PatientsForm()
        self.ui.setupUi(self)

        # Connect buttons to methods
        self.ui.btnAddPatient.clicked.connect(self.add_patient)
        self.ui.btnUpdatePatient.clicked.connect(self.update_patient)
        self.ui.btnDeletePatient.clicked.connect(self.delete_patient)
        self.ui.btnClearPatient.clicked.connect(self.clear_fields)
        self.ui.btnSearchPatient.clicked.connect(self.search_patient)

        # Table cell click
        self.ui.tableWidgetPatient.cellClicked.connect(self.on_cell_click)

        # Load initial data
        self.load_patients()

    def load_patients(self):
        conn, cursor = get_cursor()
        cursor.execute("""
            SELECT PatientID, FullName, ContactNo, [Address], Email, Gender, DateOfAdmission
            FROM Patients
            ORDER BY PatientID
        """)
        rows = cursor.fetchall()
        conn.close()

        table = self.ui.tableWidgetPatient
        table.setRowCount(0)
        for row_index, row in enumerate(rows):
            table.insertRow(row_index)
            for col_index, value in enumerate(row):
                table.setItem(row_index, col_index, QTableWidgetItem(str(value)))

    def get_form_data(self):
        return [
            self.ui.lineEditPatientID.text(),
            self.ui.lineEditFullName.text(),
            self.ui.lineEditContactNo.text(),
            self.ui.textEditAddress.toPlainText(),
            self.ui.lineEditEmail.text(),
            self.ui.comboBoxGender.currentText(),
            self.ui.dateEditDateOfAdmission.date().toString("yyyy-MM-dd")
        ]

    
    def on_cell_click(self, row, column):
        table = self.ui.tableWidgetPatient
        self.ui.lineEditPatientID.setText(table.item(row, 0).text())
        self.ui.lineEditFullName.setText(table.item(row, 1).text())
        self.ui.lineEditContactNo.setText(table.item(row, 2).text())
        self.ui.textEditAddress.setPlainText(table.item(row, 3).text())
        self.ui.lineEditEmail.setText(table.item(row, 4).text())
        self.ui.comboBoxGender.setCurrentText(table.item(row, 5).text())
        self.ui.dateEditDateOfAdmission.setDate(
            table.item(row, 6).text()
        )
    
    def clear_fields(self):
        self.ui.lineEditPatientID.clear()
        self.ui.lineEditFullName.clear()
        self.ui.lineEditContactNo.clear()
        self.ui.textEditAddress.clear()
        self.ui.lineEditEmail.clear()
        self.ui.comboBoxGender.setCurrentIndex(0)
        self.ui.dateEditDateOfAdmission.setDate(QDate.currentDate())
        self.ui.lineEditSearchPatient.clear()

    def add_patient(self):
        form_data = self.get_form_data()
        # ignore the first element (DoctorID) when validating
        data_to_validate = form_data[1:]
        if not all (data_to_validate):
            QMessageBox.warning(self , "Error" , "Please fill in all the fields")
            return
        
        conn , cursor = get_cursor()
        cursor.execute("""
            INSERT INTO Patients (FullName, ContactNo, [Address], Email, Gender, DateOfAdmission)
                VALUES (?, ?, ?, ?, ?, ?)
            """, data_to_validate)
        conn.commit()
        conn.close()
        self.load_patients()
        self.clear_fields()
        QMessageBox.information(self , "Success" , "Patient added successfully")

    def delete_patient(self):
        patient_id = self.ui.lineEditPatientID.text()
        if not patient_id:
            QMessageBox.warning(self , "Error" , "Please select a patient to delete")
            return
        confirm = QMessageBox.question(self , "Confirmation" , "Are you sure you want to delete this patient?", QMessageBox.Yes | QMessageBox.No)
        if confirm != QMessageBox.Yes:
            return
        else:
            conn , cursor = get_cursor()
            cursor.execute("DELETE FROM Patients WHERE PatientID = ?" , patient_id)
            conn.commit()
            conn.close()
            self.load_patients()
            self.clear_fields()
            QMessageBox.information(self , "Success" , "Patient deleted successfully!")

    def update_patient(self):
        form_data = self.get_form_data()
        if not all (form_data):
            QMessageBox.warning(self , "Error" , "Please select and fill all fields.")
            return
        confirm = QMessageBox.question(self , "Confirmation" , "Are you sure you want to update this patient?", QMessageBox.Yes | QMessageBox.No)
        if confirm != QMessageBox.Yes:
            return
        else:
            conn , cursor = get_cursor()
            cursor.execute("""
                UPDATE Patients
                SET FullName=?, ContactNo=?, [Address]=?, Email=?, Gender=?, DateOfAdmission=?
                WHERE PatientID=?
            """, form_data[1:] + [form_data[0]])
            conn.commit()
            conn.close()
            self.load_patients()
            self.clear_fields()
            QMessageBox.information(self , "Success" , "Patient updated successfully")

    def search_patient(self):
        search_text = self.ui.lineEditSearchPatient.text().strip()
        if not search_text:
            QMessageBox.warning(self, "Error" , "Please enter a search term")
            self.load_patients()
            return
        conn , cursor = get_cursor()
        cursor.execute("""
            SELECT PatientID, FullName, ContactNo, [Address], Email, Gender, DateOfAdmission
            FROM Patients
            WHERE PatientID LIKE ? OR FullName LIKE ?
        """, (f"%{search_text}%", f"%{search_text}%"))
        rows = cursor.fetchall()
        conn.close()

        table = self.ui.tableWidgetPatient
        table.setRowCount(0)
        for rowindex , row in enumerate(rows):
            table.insertRow(rowindex)
            for colindex , value in enumerate(row):
                table.setItem(rowindex , colindex , QTableWidgetItem(str(value)))