from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from ui.doctors_form import Ui_doctorsForm
from database.connection import get_cursor


class DoctorsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_doctorsForm()
        self.ui.setupUi(self)

        # Button connections with functions
        self.ui.btnAddDoctor.clicked.connect(self.add_doctor)
        self.ui.btnDeleteDoctor.clicked.connect(self.delete_doctor)
        self.ui.btnUpdateDoctor.clicked.connect(self.update_doctor)
        self.ui.btnClearDoctor.clicked.connect(self.clear_fields)
        self.ui.btnSearchDoctor.clicked.connect(self.search_doctor)

        self.ui.tableWidgetDoctor.cellClicked.connect(self.on_cell_click)

        self.load_doctors()
    

    def load_doctors(self):
        conn , cursor = get_cursor()
        cursor.execute("""
            SELECT DoctorID, FullName, ContactNo, [Address], Email, Gender, Specialization, Experience
            FROM Doctors
        """)
        rows = cursor.fetchall()
        conn.close()

        table = self.ui.tableWidgetDoctor
        table.setRowCount(0)
        for rowindex , row in enumerate(rows):
            table.insertRow(rowindex)
            for colindex , value in enumerate(row):
                table.setItem(rowindex , colindex , QTableWidgetItem(str(value)))
    

    def get_form_data(self):
        return [
            self.ui.lineEditDoctorID.text(),
            self.ui.lineEditFullName.text(),
            self.ui.lineEditContactNo.text(),
            self.ui.textEditAddress.toPlainText(),
            self.ui.lineEditEmail.text(),
            self.ui.comboBoxGender.currentText(),
            self.ui.comboBoxSpecialization.currentText(),
            self.ui.spinBoxExperience.value()
        ]
    
    def on_cell_click(self, row , column):
        table = self.ui.tableWidgetDoctor
        self.ui.lineEditDoctorID.setText(table.item(row, 0).text())
        self.ui.lineEditFullName.setText(table.item(row, 1).text())
        self.ui.lineEditContactNo.setText(table.item(row, 2).text())
        self.ui.textEditAddress.setPlainText(table.item(row, 3).text())
        self.ui.lineEditEmail.setText(table.item(row, 4).text())
        self.ui.comboBoxGender.setCurrentText(table.item(row, 5).text())
        self.ui.comboBoxSpecialization.setCurrentText(table.item(row, 6).text())
        self.ui.spinBoxExperience.setValue(int(table.item(row, 7).text()))
    
    def clear_fields(self):
        self.ui.lineEditDoctorID.clear()
        self.ui.lineEditFullName.clear()
        self.ui.lineEditContactNo.clear()
        self.ui.textEditAddress.clear()
        self.ui.lineEditEmail.clear()
        self.ui.comboBoxGender.setCurrentIndex(0)
        self.ui.comboBoxSpecialization.setCurrentIndex(0)
        self.ui.spinBoxExperience.setValue(0)
        self.ui.lineEditSearchDoctor.clear()
    
    def add_doctor(self):
        form_data = self.get_form_data()
        # ignore the first element (DoctorID) when validating
        data_to_validate = form_data[1:]
        if not all (data_to_validate):
            QMessageBox.warning(self , "Error" , "Please fill in all the fields")
            return
        
        conn , cursor = get_cursor()
        cursor.execute("""
            INSERT INTO Doctors (FullName, ContactNo, Address, Email, Gender, Specialization, Experience)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, form_data[1:])
        conn.commit()
        conn.close()
        self.load_doctors()
        self.clear_fields()
        QMessageBox.information(self , "Success" , "Doctor added successfully")

    def delete_doctor(self):
        doctor_id = self.ui.lineEditDoctorID.text()
        if not doctor_id:
            QMessageBox.warning(self , "Error" , "Please select a doctor to delete")
            return
        confirm = QMessageBox.question(self , "Confirmation" , "Are you sure you want to delete this doctor?", QMessageBox.Yes | QMessageBox.No)
        if confirm != QMessageBox.Yes:
            return
        else:
            conn , cursor = get_cursor()
            cursor.execute("DELETE FROM Doctors WHERE DoctorID = ?" , doctor_id)
            conn.commit()
            conn.close()
            self.load_doctors()
            self.clear_fields()
            QMessageBox.information(self , "Success" , "Doctor deleted successfully")


    def update_doctor(self):
        form_data = self.get_form_data()
        if not all (form_data):
            QMessageBox.warning(self , "Error" , "Please fill in all the fields")
            return
        confirm = QMessageBox.question(self , "Confirmation" , "Are you sure you want to update this doctor?", QMessageBox.Yes | QMessageBox.No)
        if confirm != QMessageBox.Yes:
            return
        else:
            conn , cursor = get_cursor()
            cursor.execute("""
            UPDATE Doctors
            SET FullName=?, ContactNo=?, Address=?, Email=?, Gender=?, Specialization=?, Experience=?
            WHERE DoctorID=?
            """, form_data[1:] + [form_data[0]])
            conn.commit()
            conn.close()
            self.load_doctors()
            self.clear_fields()
            QMessageBox.information(self , "Success" , "Doctor updated successfully")

    
    def search_doctor(self):
        search_text = self.ui.lineEditSearchDoctor.text().strip()
        if not search_text:
            QMessageBox.warning(self, "Error" , "Please enter a search term")
            self.load_doctors()
            return
        conn , cursor = get_cursor()
        cursor.execute("""
            SELECT DoctorID, FullName, ContactNo, [Address], Email, Gender, Specialization, Experience
            FROM Doctors
            WHERE DoctorID LIKE ? OR FullName LIKE ?
        """,(f"%{search_text}%", f"%{search_text}%"))
        rows = cursor.fetchall()
        conn.close()

        table = self.ui.tableWidgetDoctor
        table.setRowCount(0)
        for rowindex , row in enumerate(rows):
            table.insertRow(rowindex)
            for colindex , value in enumerate(row):
                table.setItem(rowindex , colindex , QTableWidgetItem(str(value)))





