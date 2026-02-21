from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtWidgets import QMessageBox, QFileDialog
from PySide6.QtGui import QTextDocument, QPageLayout
from PySide6.QtPrintSupport import QPrinter, QPrintDialog
from PySide6.QtCore import QMarginsF,QDate
from ui.billing_form import Ui_BillingForm
from database.connection import get_cursor

class BillingForm(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_BillingForm()
        self.ui.setupUi(self)

        # Initialize default date
        self.ui.dateEditDateOfBilling.setDate(QDate.currentDate())

        # Map for appointments
        self.appointment_map = {}

        # Load data
        self.load_appointments()
        self.load_billing_records()

        # Connect signals
        self.ui.comboBoxAppointmentID.currentIndexChanged.connect(self.on_appointment_changed)
        self.ui.lineEditConsultationFee.textChanged.connect(self.update_total)
        self.ui.lineEditLabCharges.textChanged.connect(self.update_total)
        self.ui.lineEditMedicineCharges.textChanged.connect(self.update_total)

        self.ui.btnAddBill.clicked.connect(self.add_billing)
        self.ui.btnUpdateBill.clicked.connect(self.update_billing)
        self.ui.btnDeleteBill.clicked.connect(self.delete_billing)
        self.ui.btnClearBill.clicked.connect(self.clear_fields)
        self.ui.btnSearchBill.clicked.connect(self.search_billing)
        self.ui.btnPrintInvoice.clicked.connect(self.print_invoice)

        self.ui.tableWidgetBilling.cellClicked.connect(self.on_cell_click)

    def load_appointments(self):
        """Populate ComboBox with appointments and build map."""
        conn, cursor = get_cursor()
        cursor.execute("""
            SELECT A.AppointmentID, A.PatientID, A.DoctorID, P.FullName, D.FullName
            FROM Appointments A
            JOIN Patients P ON A.PatientID=P.PatientID
            JOIN Doctors D ON A.DoctorID=D.DoctorID
            ORDER BY A.AppointmentDate DESC
        """)
        rows = cursor.fetchall()
        conn.close()

        cb = self.ui.comboBoxAppointmentID
        cb.clear()
        cb.addItem("Select Appointment", None)
        self.appointment_map.clear()

        for appt_id, pid, did, pname, dname in rows:
            key = f"{appt_id} - {pname} - {dname}"
            cb.addItem(key, appt_id)
            self.appointment_map[key] = (appt_id, pid, did, pname, dname)

    def load_billing_records(self):
        """Load billing records into the table."""
        conn, cursor = get_cursor()
        cursor.execute("""
            SELECT B.BillingID, P.FullName, D.FullName, B.AppointmentID,
                   B.BillingDate, B.ConsultationFee, B.LabCharges,
                   B.MedicalCharges, B.TotalAmount, B.Status
            FROM Billing B
            JOIN Patients P ON B.PatientID=P.PatientID
            JOIN Doctors D  ON B.DoctorID=D.DoctorID
            ORDER BY B.BillingDate DESC
        """)
        records = cursor.fetchall()
        conn.close()

        tbl = self.ui.tableWidgetBilling
        tbl.setRowCount(0)
        tbl.setColumnCount(10)
        tbl.setHorizontalHeaderLabels([
            "BillingID", "Patient", "Doctor", "AppointmentID", "BillingDate",
            "ConsultationFee", "LabCharges", "MedicalCharges", "TotalAmount", "Status"
        ])
        for r, row in enumerate(records):
            tbl.insertRow(r)
            for c, val in enumerate(row):
                tbl.setItem(r, c, QTableWidgetItem(str(val)))

    def on_appointment_changed(self, index):
        """When the user picks an appointment, fill in the two ID fields."""
        text = self.ui.comboBoxAppointmentID.currentText()
        data = self.appointment_map.get(text)
        if data:
            _, pid, did, _, _ = data
            self.ui.lineEditPatientID.setText(str(pid))
            self.ui.lineEditDoctorID.setText(str(did))
        else:
            self.ui.lineEditPatientID.clear()
            self.ui.lineEditDoctorID.clear()

    def update_total(self):
        """Recompute Total = Consultation + Lab + Medicine."""
        def to_float(widget):
            try:
                return float(widget.text())
            except:
                return 0.0

        total = (
            to_float(self.ui.lineEditConsultationFee) +
            to_float(self.ui.lineEditLabCharges) +
            to_float(self.ui.lineEditMedicineCharges)
        )
        self.ui.lineEditTotalAmount.setText(f"{total:.2f}")

    def get_form_data(self):
        """Return a tuple or None if invalid."""
        key = self.ui.comboBoxAppointmentID.currentText()
        rec = self.appointment_map.get(key)
        if not rec:
            return None
        appt_id, pid, did, _, _ = rec
        date = self.ui.dateEditDateOfBilling.date().toString("yyyy-MM-dd")
        consult = self.ui.lineEditConsultationFee.text().strip()
        lab     = self.ui.lineEditLabCharges.text().strip()
        med     = self.ui.lineEditMedicineCharges.text().strip()
        status  = self.ui.comboBoxStatus.currentText().strip()
        return appt_id, pid, did, date, consult, lab, med, status

    def validate_form(self):
        """Ensure all numeric fields & status are valid."""
        data = self.get_form_data()
        if not data:
            QMessageBox.warning(self, "Validation Error", "Select a valid appointment.")
            return False
        _, _, _, _, consult, lab, med, status = data
        for val in (consult, lab, med):
            if not val or not val.replace('.', '', 1).isdigit():
                QMessageBox.warning(self, "Validation Error", "Charges must be numeric.")
                return False
        if status not in ("Paid", "Unpaid", "Pending"):
            QMessageBox.warning(self, "Validation Error", "Select a valid status.")
            return False
        return True

    def add_billing(self):
        if not self.validate_form():
            return
        appt_id, pid, did, date, consult, lab, med, status = self.get_form_data()
        conn, cursor = get_cursor()
        cursor.execute(
            "INSERT INTO Billing "
            "(AppointmentID, PatientID, DoctorID, BillingDate, "
            "ConsultationFee, LabCharges, MedicalCharges, Status) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (appt_id, pid, did, date, consult, lab, med, status)
        )
        conn.commit()
        conn.close()
        QMessageBox.information(self, "Success", "Billing record added.")
        self.load_billing_records()
        self.clear_fields()

    def update_billing(self):
        row = self.ui.tableWidgetBilling.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select a record first.")
            return
        billing_id = self.ui.tableWidgetBilling.item(row, 0).text()
        if not self.validate_form():
            return
        appt_id, pid, did, date, consult, lab, med, status = self.get_form_data()
        conn, cursor = get_cursor()
        cursor.execute(
            "UPDATE Billing SET AppointmentID=?, PatientID=?, DoctorID=?, BillingDate=?, "
            "ConsultationFee=?, LabCharges=?, MedicalCharges=?, Status=? "
            "WHERE BillingID=?",
            (appt_id, pid, did, date, consult, lab, med, status, billing_id)
        )
        conn.commit()
        conn.close()
        QMessageBox.information(self, "Success", "Billing record updated.")
        self.load_billing_records()
        self.clear_fields()

    def delete_billing(self):
        row = self.ui.tableWidgetBilling.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select a record first.")
            return
        billing_id = self.ui.tableWidgetBilling.item(row, 0).text()
        reply = QMessageBox.question(self, "Confirm Delete", "Delete this billing record?",
                                     QMessageBox.Yes|QMessageBox.No)
        if reply == QMessageBox.Yes:
            conn, cursor = get_cursor()
            cursor.execute("DELETE FROM Billing WHERE BillingID=?", (billing_id,))
            conn.commit()
            conn.close()
            QMessageBox.information(self, "Deleted", "Billing record deleted.")
            self.load_billing_records()
            self.clear_fields()

    def search_billing(self):
        term = self.ui.lineEditSearchBill.text().strip()
        if not term:
            QMessageBox.warning(self, "Input Error", "Please enter a search term.")
            self.load_billing_records()
            return

        like = f"%{term}%"
        conn, cursor = get_cursor()
        cursor.execute("""
            SELECT B.BillingID, P.FullName, D.FullName, B.AppointmentID,
                   B.BillingDate, B.ConsultationFee, B.LabCharges,
                   B.MedicalCharges, B.TotalAmount, B.Status
            FROM Billing B
            JOIN Patients P ON B.PatientID=P.PatientID
            JOIN Doctors D  ON B.DoctorID=D.DoctorID
            WHERE CAST(B.BillingID AS NVARCHAR) LIKE ?
               OR P.FullName LIKE ? OR D.FullName LIKE ?
               OR CAST(B.BillingDate AS NVARCHAR) LIKE ? OR B.Status LIKE ?
        """, (like, like, like, like, like))
        rows = cursor.fetchall()
        conn.close()

        table = self.ui.tableWidgetBilling
        table.setRowCount(0)
        for r, row_data in enumerate(rows):
            table.insertRow(r)
            for c, val in enumerate(row_data):
                table.setItem(r, c, QTableWidgetItem(str(val)))

    def on_cell_click(self, row, col):
        """Populate form fields from the clicked table row."""
        tbl = self.ui.tableWidgetBilling
        self.ui.lineEditBillingID.setText(tbl.item(row, 0).text())
        # find the matching comboBox entry
        pid = tbl.item(row, 3).text()
        pname = tbl.item(row, 1).text()
        dname = tbl.item(row, 2).text()
        key = f"{pid} - {pname} - {dname}"
        idx = self.ui.comboBoxAppointmentID.findText(key)
        if idx >= 0:
            self.ui.comboBoxAppointmentID.setCurrentIndex(idx)
        self.ui.dateEditDateOfBilling.setDate(QDate.fromString(tbl.item(row, 4).text(), "yyyy-MM-dd"))
        self.ui.lineEditConsultationFee.setText(tbl.item(row, 5).text())
        self.ui.lineEditLabCharges.setText(tbl.item(row, 6).text())
        self.ui.lineEditMedicineCharges.setText(tbl.item(row, 7).text())
        self.ui.lineEditTotalAmount.setText(tbl.item(row, 8).text())
        self.ui.comboBoxStatus.setCurrentText(tbl.item(row, 9).text())

    def clear_fields(self):
        """Reset all input widgets back to their defaults."""
        self.ui.comboBoxAppointmentID.setCurrentIndex(0)
        self.ui.lineEditBillingID.clear()
        self.ui.dateEditDateOfBilling.setDate(QDate.currentDate())
        self.ui.lineEditConsultationFee.clear()
        self.ui.lineEditLabCharges.clear()
        self.ui.lineEditMedicineCharges.clear()
        self.ui.lineEditTotalAmount.clear()
        self.ui.comboBoxStatus.setCurrentIndex(0)
        self.ui.lineEditSearchBill.clear()
        self.ui.tableWidgetBilling.clearSelection()

    class BillingForm(QWidget):
        def __init__(self):
            super().__init__()
            self.ui = Ui_BillingForm()
            self.ui.setupUi(self)

            # Initialize default date
            self.ui.dateEditDateOfBilling.setDate(QDate.currentDate())

            # Map for appointments: text -> (appt_id, pid, did, pname, dname)
            self.appointment_map = {}

            # Load dropdown and table
            self.load_appointments()
            self.load_billing_records()

            # Connect signals
            self.ui.btnAddBill.clicked.connect(self.add_billing)
            self.ui.btnUpdateBill.clicked.connect(self.update_billing)
            self.ui.btnDeleteBill.clicked.connect(self.delete_billing)
            self.ui.btnClearBill.clicked.connect(self.clear_fields)
            self.ui.btnSearchBill.clicked.connect(self.search_billing)
            self.ui.btnPrintInvoice.clicked.connect(self.print_invoice)

            self.ui.comboBoxAppointmentID.currentIndexChanged.connect(self.on_appointment_changed)
            self.ui.lineEditConsultationFee.textChanged.connect(self.update_total)
            self.ui.lineEditLabCharges.textChanged.connect(self.update_total)
            self.ui.lineEditMedicineCharges.textChanged.connect(self.update_total)
            self.ui.tableWidgetBilling.cellClicked.connect(self.on_cell_click)


        def load_appointments(self):
            """Populate the appointments combo and build the lookup map."""
            conn, cursor = get_cursor()
            cursor.execute("""
            SELECT A.AppointmentID, A.PatientID, A.DoctorID, P.FullName, D.FullName
            FROM Appointments A
            JOIN Patients P ON A.PatientID = P.PatientID
            JOIN Doctors  D ON A.DoctorID  = D.DoctorID
            ORDER BY A.AppointmentDate DESC
            """)
            rows = cursor.fetchall()
            conn.close()

            cb = self.ui.comboBoxAppointmentID
            cb.clear()
            cb.addItem("Select Appointment", None)
            self.appointment_map.clear()
            for appt_id, pid, did, pname, dname in rows:
                text = f"{appt_id} — {pname} — {dname}"
                cb.addItem(text, appt_id)
                self.appointment_map[text] = (appt_id, pid, did, pname, dname)


        def load_billing_records(self):
            """Fill the table with all billing records."""
            conn, cursor = get_cursor()
            cursor.execute("""
                SELECT B.BillingID, P.FullName, D.FullName, B.AppointmentID,
                   B.BillingDate, B.ConsultationFee, B.LabCharges,
                   B.MedicalCharges, B.TotalAmount, B.Status
                FROM Billing B
                JOIN Patients P ON B.PatientID = P.PatientID
                JOIN Doctors  D ON B.DoctorID  = D.DoctorID
                ORDER BY B.BillingDate DESC
                """)
            records = cursor.fetchall()
            conn.close()

            tbl = self.ui.tableWidgetBilling
            tbl.setRowCount(0)
            tbl.setColumnCount(10)
            tbl.setHorizontalHeaderLabels([
            "BillingID","Patient","Doctor","ApptID","Date",
            "Consult","Lab","Medicine","Total","Status"
            ])
            for r, row in enumerate(records):
                tbl.insertRow(r)
                for c, val in enumerate(row):
                    tbl.setItem(r, c, QTableWidgetItem(str(val)))


        def on_appointment_changed(self, index):
            """When the user picks an appointment, fill the Billing-ID field."""
            txt = self.ui.comboBoxAppointmentID.currentText()
            rec = self.appointment_map.get(txt)
            if not rec:
                self.ui.lineEditBillingID.clear()
                return

            appt_id, pid, did, pname, dname = rec
            self.ui.lineEditBillingID.setText(str(appt_id))


        def update_total(self):
            """Recompute Total = consult + lab + medicine."""
        def val(widget):
            try: return float(widget.text())
            except: return 0.0

            total = (
                val(self.ui.lineEditConsultationFee)
                + val(self.ui.lineEditLabCharges)
                + val(self.ui.lineEditMedicineCharges)
                )
            self.ui.lineEditTotalAmount.setText(f"{total:.2f}")


    def get_form_data(self):
        """Return a tuple or None if invalid."""
        txt = self.ui.comboBoxAppointmentID.currentText()
        rec = self.appointment_map.get(txt)
        if not rec:
            QMessageBox.warning(self, "Validation Error", "Select a valid appointment.")
            return None

        appt_id, pid, did, pname, dname = rec
        date    = self.ui.dateEditDateOfBilling.date().toString("yyyy-MM-dd")
        consult = self.ui.lineEditConsultationFee.text()
        lab     = self.ui.lineEditLabCharges.text()
        med     = self.ui.lineEditMedicineCharges.text()
        status  = self.ui.comboBoxStatus.currentText()

        # numeric check
        for field in (consult, lab, med):
            try: float(field)
            except:
                QMessageBox.warning(self, "Validation Error", "Charges must be numeric.")
                return None

        if status not in ("Paid","Unpaid","Pending"):
            QMessageBox.warning(self, "Validation Error", "Select a valid status.")
            return None

        return appt_id, pid, did, date, consult, lab, med, status


    def add_billing(self):
        data = self.get_form_data()
        if not data: return
        appt_id, pid, did, date, consult, lab, med, status = data

        conn, cursor = get_cursor()
        cursor.execute("""
            INSERT INTO Billing
            (AppointmentID, PatientID, DoctorID, BillingDate,
             ConsultationFee, LabCharges, MedicalCharges, Status)
            VALUES (?,?,?,?,?,?,?,?)
        """, (appt_id, pid, did, date, consult, lab, med, status))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Billing record added.")
        self.load_billing_records()
        self.clear_fields()


    def update_billing(self):
        row = self.ui.tableWidgetBilling.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select a record to update.")
            return

        billing_id = self.ui.tableWidgetBilling.item(row, 0).text()
        data = self.get_form_data()
        if not data: return
        appt_id, pid, did, date, consult, lab, med, status = data

        conn, cursor = get_cursor()
        cursor.execute("""
            UPDATE Billing
            SET AppointmentID=?, PatientID=?, DoctorID=?,
                BillingDate=?, ConsultationFee=?,
                LabCharges=?, MedicalCharges=?, Status=?
            WHERE BillingID=?
        """, (appt_id, pid, did, date, consult, lab, med, status, billing_id))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Billing record updated.")
        self.load_billing_records()
        self.clear_fields()


    def delete_billing(self):
        row = self.ui.tableWidgetBilling.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select a record to delete.")
            return

        billing_id = self.ui.tableWidgetBilling.item(row, 0).text()
        resp = QMessageBox.question(self, "Confirm Delete",
            "Delete billing record?", QMessageBox.Yes|QMessageBox.No)
        if resp != QMessageBox.Yes:
            return

        conn, cursor = get_cursor()
        cursor.execute("DELETE FROM Billing WHERE BillingID=?", (billing_id,))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Deleted", "Billing record removed.")
        self.load_billing_records()
        self.clear_fields()


    def search_billing(self):
        term = self.ui.lineEditSearchBill.text().strip()
        if not term:
            self.load_billing_records()
            return

        like = f"%{term}%"
        conn, cursor = get_cursor()
        cursor.execute("""
            SELECT B.BillingID, P.FullName, D.FullName, B.AppointmentID,
                   B.BillingDate, B.ConsultationFee, B.LabCharges,
                   B.MedicalCharges, B.TotalAmount, B.Status
            FROM Billing B
            JOIN Patients P ON B.PatientID=P.PatientID
            JOIN Doctors  D ON B.DoctorID =D.DoctorID
            WHERE CAST(B.BillingID AS NVARCHAR) LIKE ?
               OR P.FullName LIKE ?
               OR D.FullName LIKE ?
               OR CAST(B.BillingDate AS NVARCHAR) LIKE ?
               OR B.Status LIKE ?
        """, (like, like, like, like, like))
        rows = cursor.fetchall()
        conn.close()

        tbl = self.ui.tableWidgetBilling
        tbl.setRowCount(0)
        for r, row in enumerate(rows):
            tbl.insertRow(r)
            for c, val in enumerate(row):
                tbl.setItem(r, c, QTableWidgetItem(str(val)))


    def on_cell_click(self, row, col):
        """Populate form fields when user clicks a table row."""
        tbl = self.ui.tableWidgetBilling
        self.ui.lineEditBillingID.setText(tbl.item(row,0).text())
        appt_id = tbl.item(row,3).text()
        patient = tbl.item(row,1).text()
        doctor  = tbl.item(row,2).text()

        # select the matching combo entry
        combo_txt = f"{appt_id} — {patient} — {doctor}"
        idx = self.ui.comboBoxAppointmentID.findText(combo_txt)
        if idx >= 0:
            self.ui.comboBoxAppointmentID.setCurrentIndex(idx)

        self.ui.dateEditDateOfBilling.setDate(
            QDate.fromString(tbl.item(row,4).text(), "yyyy-MM-dd")
        )
        self.ui.lineEditConsultationFee.setText(tbl.item(row,5).text())
        self.ui.lineEditLabCharges.setText(      tbl.item(row,6).text())
        self.ui.lineEditMedicineCharges.setText( tbl.item(row,7).text())
        self.ui.lineEditTotalAmount.setText(     tbl.item(row,8).text())
        self.ui.comboBoxStatus.setCurrentText(tbl.item(row,9).text())


    def clear_fields(self):
        """Reset all fields to defaults."""
        self.ui.comboBoxAppointmentID.setCurrentIndex(0)
        self.ui.lineEditBillingID.clear()
        self.ui.dateEditDateOfBilling.setDate(QDate.currentDate())
        self.ui.lineEditConsultationFee.clear()
        self.ui.lineEditLabCharges.clear()
        self.ui.lineEditMedicineCharges.clear()
        self.ui.lineEditTotalAmount.clear()
        self.ui.comboBoxStatus.setCurrentIndex(0)
        self.ui.lineEditSearchBill.clear()
        self.ui.tableWidgetBilling.clearSelection()


    def print_invoice(self):
        row = self.ui.tableWidgetBilling.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select a billing record first.")
            return

        tbl = self.ui.tableWidgetBilling
        billing_id = tbl.item(row, 0).text()
        patient    = tbl.item(row, 1).text()
        doctor     = tbl.item(row, 2).text()
        appt_id    = tbl.item(row, 3).text()
        date       = tbl.item(row, 4).text()
        consult    = tbl.item(row, 5).text()
        lab        = tbl.item(row, 6).text()
        meds       = tbl.item(row, 7).text()
        total      = tbl.item(row, 8).text()
        status     = tbl.item(row, 9).text()

        html = f"""
    <html><head><style>
      body {{ font-family: "Segoe UI", sans-serif; }}
      h1 {{ color:#0078d7; text-align:center; }}
      table {{ width:100%; border-collapse:collapse; margin-top:20px; }}
      th, td {{ padding:8px; border:1px solid #ccc; }}
      th {{ background:#e0f7fa; }}
    </style></head><body>
      <h1>Invoice #{billing_id}</h1>
      <p><strong>Date:</strong> {date}</p>
      <p><strong>Appointment ID:</strong> {appt_id}</p>
      <p><strong>Patient:</strong> {patient}</p>
      <p><strong>Doctor:</strong> {doctor}</p>
      <table>
        <tr><th>Description</th><th>Amount</th></tr>
        <tr><td>Consultation Fee</td><td align="right">{consult}</td></tr>
        <tr><td>Lab Charges</td><td align="right">{lab}</td></tr>
        <tr><td>Medical Charges</td><td align="right">{meds}</td></tr>
        <tr><th align="right">Total</th><th align="right">{total}</th></tr>
        <tr><td colspan="2"><strong>Status:</strong> {status}</td></tr>
      </table>
    </body></html>
    """

        doc = QTextDocument()
        doc.setHtml(html)

        # Ask the user what they want to do
        msg = QMessageBox(self)
        msg.setWindowTitle("Print or Save")
        msg.setText("Choose how to proceed with the invoice:")
        btn_print = msg.addButton("Print", QMessageBox.AcceptRole)
        btn_save  = msg.addButton("Save as PDF", QMessageBox.AcceptRole)
        msg.addButton("Cancel", QMessageBox.RejectRole)
        msg.exec()

        selected = msg.clickedButton()

        if selected == btn_print:
            printer = QPrinter(QPrinter.HighResolution)
            printer.setPageMargins(QMarginsF(12, 12, 12, 12), QPageLayout.Millimeter)
            print_dialog = QPrintDialog(printer, self)
            if print_dialog.exec() == QPrintDialog.Accepted:
                doc.print(printer)

        elif selected == btn_save:
            path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Invoice as PDF",
            f"Invoice_{billing_id}.pdf",
            "PDF Files (*.pdf)"
            )
            if path:
                printer = QPrinter(QPrinter.HighResolution)
                printer.setOutputFormat(QPrinter.PdfFormat)
                printer.setOutputFileName(path)
                printer.setPageMargins(QMarginsF(12, 12, 12, 12), QPageLayout.Millimeter)
                doc.print_(printer)
                QMessageBox.information(self, "Saved", f"Invoice saved to:\n{path}")

        self.clear_fields()