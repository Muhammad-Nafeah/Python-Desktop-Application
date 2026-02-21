# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'appointments_form.ui'
##
## Created by: Qt User Interface Compiler version 6.9.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFrame,
    QGridLayout, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QScrollArea, QSizePolicy,
    QTableWidget, QTableWidgetItem, QTimeEdit, QVBoxLayout,
    QWidget)
import ui.resource_rc as resource_rc

class Ui_AppointmentManagementForm(object):
    def setupUi(self, AppointmentManagementForm):
        if not AppointmentManagementForm.objectName():
            AppointmentManagementForm.setObjectName(u"AppointmentManagementForm")
        AppointmentManagementForm.resize(987, 683)
        AppointmentManagementForm.setStyleSheet(u"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"1) Background Gradient\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QWidget#AppointmentManagementForm {\n"
"    background: qradialgradient(\n"
"        cx:0.5, cy:0.5, radius:0.8,\n"
"        fx:0.5, fy:0.5,\n"
"        stop:0 #ffffff, stop:1 #e0f7fa\n"
"    );\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"2) Floating Card Container\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QFrame#frame {\n"
"    background-color: #ffffff;\n"
"    border-radius: 16px;\n"
"    padding: 24px;\n"
"    box-shadow: 0 12px 24px rgba(0,0,0,0.08);\n"
"    transition: box-shadow 200ms ease;\n"
"}\n"
"QFrame#frame:hover {\n"
"    box-shadow: 0 20px 40px rgba(0,0,0,0.12);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"3) Section Title (\u201cAppointments Management\u201d)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelAppointmentManagement {\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 24pt;\n"
"    color: #0078d7;\n"
"    margin-bottom: 12px;\n"
"    font-weight: 700;\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"4) Form Labels & Inputs\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel {\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"    color: #333333;\n"
"    padding-right: 6px;\n"
"}\n"
"\n"
"QLineEdit, QComboBox, QDateEdit, QTimeEdit {\n"
"    background-color: #fbfcff;\n"
"    border: 1px solid #ccddee;\n"
"    border-radius: 8px;\n"
"    padding: 8px 10px;\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"    transition:"
                        " border 200ms ease, background 200ms ease;\n"
"}\n"
"\n"
"QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QTimeEdit:focus {\n"
"    border: 1px solid #0078d7;\n"
"    background: #eef5ff;\n"
"}\n"
"\n"
"/* Placeholder text styling */\n"
"QLineEdit[placeholderText] {\n"
"    color: #999999;\n"
"    font-style: italic;\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"5) Icon Label (\u201cAppointment\u201d)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelAppointment {\n"
"    min-width: 100px;\n"
"    min-height: 100px;\n"
"    background-color: #ffffff;\n"
"    border: 1px solid rgba(0,0,0,0);\n"
"    border-radius: 12px;\n"
"    background-repeat: no-repeat;\n"
"    background-position: center;\n"
"    background-size: contain;\n"
"    transition: box-shadow 200ms ease, transform 200ms ease;\n"
"    box-shadow: 0 4px 12px rgba(0,0,0,0.08);\n"
"}\n"
"QLabel#labelAppointment:hover {\n"
"    box-shadow: 0 12px 24px rgba(0,0,0,0.16);\n"
"    transform: translateY(-4px);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"6) Action Buttons (Blue Accent)\n"
"\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton#btnAddAppointment,\n"
"QPushButton#btnUpdateAppointment,\n"
"QPushButton#btnClearAppointment,\n"
"QPushButton#btnSearchAppointment {\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 10pt;\n"
"    color: #ffffff;\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #0078d7, stop:1 #005fa1\n"
"    );\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 16px;\n"
"    min-width: 60px;\n"
"    box-shadow: 0 4px 8px rgba(0,0,0,0.1);\n"
"    transition: background 180ms ease, transform 120ms ease;\n"
"}\n"
"QPushButton#btnAddAppointment:hover,\n"
"QPushButton#btnUpdateAppointment:hover,\n"
"QPushButton#"
                        "btnClearAppointment:hover,\n"
"QPushButton#btnSearchAppointment:hover {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #005fa1, stop:1 #004377\n"
"    );\n"
"    transform: translateY(-2px);\n"
"}\n"
"QPushButton#btnAddAppointment:pressed,\n"
"QPushButton#btnUpdateAppointment:pressed,\n"
"QPushButton#btnClearAppointment:pressed,\n"
"QPushButton#btnSearchAppointment:pressed {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #004377, stop:1 #002f5b\n"
"    );\n"
"    transform: translateY(0px);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"7) Delete Button (Red Accent)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton#btnDeleteAppointment {\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 10pt;\n"
"    color: #ffffff;\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #d32f2f, stop:1 #b71c1c\n"
"    );\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 16px;\n"
"    min-width: 60px;\n"
"    box-shadow: 0 4px 8px rgba(0,0,0,0.1);\n"
"    transition: background 180ms ease, transform 120ms ease;\n"
"}\n"
"QPushButton#btnDeleteAppointment:hover {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #b71c1c, stop:1 #7f0000\n"
"    );\n"
"    transform: translateY(-2px);\n"
"}\n"
"QPus"
                        "hButton#btnDeleteAppointment:pressed {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #7f0000, stop:1 #4a0000\n"
"    );\n"
"    transform: translateY(0px);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"8) Data Table Styling\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QTableWidget#tableWidgetAppointment {\n"
"    background-color: #ffffff;"
                        "\n"
"    alternate-background-color: #f0f6ff;\n"
"    gridline-color: #ddeeff;\n"
"    selection-background-color: #e1edff;\n"
"    selection-color: #000000;\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"}\n"
"QHeaderView::section {\n"
"    background-color: #0078d7;\n"
"    color: white;\n"
"    padding: 6px;\n"
"    border: none;\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 10pt;\n"
"}\n"
"QTableWidget::item {\n"
"    padding: 4px;\n"
"}\n"
"QTableWidget::item:selected {\n"
"    background-color: #c6dbff;\n"
"    color: #000000;\n"
"}\n"
"QTableWidget:focus {\n"
"    outline: none;\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"9) S"
                        "crollArea Scrollbar (Minimalist)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QScrollBar:vertical {\n"
"    background: transparent;\n"
"    width: 8px;\n"
"    margin: 0px;\n"
"}\n"
"QScrollBar::handle:vertical {\n"
"    background: rgba(0,120,215,0.5);\n"
"    border-radius: 4px;\n"
"    min-height: 20px;\n"
"}\n"
"QScrollBar::add-line, QScrollBar::sub-line {\n"
"    height: 0px;\n"
"}\n"
"QScrollBar::add-page, QScrollBar::sub-page {\n"
"    background: none;\n"
"}\n"
"")
        self.verticalLayout = QVBoxLayout(AppointmentManagementForm)
        self.verticalLayout.setSpacing(9)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.scrollArea = QScrollArea(AppointmentManagementForm)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 959, 840))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.scrollAreaWidgetContents.sizePolicy().hasHeightForWidth())
        self.scrollAreaWidgetContents.setSizePolicy(sizePolicy)
        self.scrollAreaWidgetContents.setMinimumSize(QSize(0, 0))
        self.scrollAreaWidgetContents.setMaximumSize(QSize(16777215, 16777215))
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setSpacing(16)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(20, 20, 20, 20)
        self.frame = QFrame(self.scrollAreaWidgetContents)
        self.frame.setObjectName(u"frame")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy1)
        self.frame.setMinimumSize(QSize(750, 800))
        self.frame.setMaximumSize(QSize(750, 800))
        self.frame.setStyleSheet(u"")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame)
        self.verticalLayout_4.setSpacing(20)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.labelAppointmentManagement = QLabel(self.frame)
        self.labelAppointmentManagement.setObjectName(u"labelAppointmentManagement")
        self.labelAppointmentManagement.setStyleSheet(u"")
        self.labelAppointmentManagement.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout.addWidget(self.labelAppointmentManagement)

        self.labelAppointment = QLabel(self.frame)
        self.labelAppointment.setObjectName(u"labelAppointment")
        self.labelAppointment.setStyleSheet(u"image: url(:/ui/images/images/appoint.png);")

        self.horizontalLayout.addWidget(self.labelAppointment)


        self.verticalLayout_4.addLayout(self.horizontalLayout)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setHorizontalSpacing(12)
        self.labelDoctor = QLabel(self.frame)
        self.labelDoctor.setObjectName(u"labelDoctor")
        self.labelDoctor.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelDoctor, 3, 0, 1, 1)

        self.labelAppointmentID = QLabel(self.frame)
        self.labelAppointmentID.setObjectName(u"labelAppointmentID")
        self.labelAppointmentID.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelAppointmentID, 0, 0, 1, 1)

        self.comboBoxDoctor = QComboBox(self.frame)
        self.comboBoxDoctor.setObjectName(u"comboBoxDoctor")
        self.comboBoxDoctor.setMinimumSize(QSize(0, 0))
        self.comboBoxDoctor.setMaximumSize(QSize(16777215, 16777215))
        self.comboBoxDoctor.setStyleSheet(u"")

        self.gridLayout.addWidget(self.comboBoxDoctor, 3, 1, 1, 1)

        self.dateEditDate = QDateEdit(self.frame)
        self.dateEditDate.setObjectName(u"dateEditDate")
        self.dateEditDate.setMinimumSize(QSize(0, 0))
        self.dateEditDate.setMaximumSize(QSize(16777215, 16777215))
        self.dateEditDate.setStyleSheet(u"")

        self.gridLayout.addWidget(self.dateEditDate, 4, 1, 1, 1)

        self.labelPatient = QLabel(self.frame)
        self.labelPatient.setObjectName(u"labelPatient")
        self.labelPatient.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelPatient, 2, 0, 1, 1)

        self.comboBoxPatient = QComboBox(self.frame)
        self.comboBoxPatient.setObjectName(u"comboBoxPatient")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.comboBoxPatient.sizePolicy().hasHeightForWidth())
        self.comboBoxPatient.setSizePolicy(sizePolicy2)
        self.comboBoxPatient.setMaximumSize(QSize(16777215, 16777215))
        self.comboBoxPatient.setStyleSheet(u"")

        self.gridLayout.addWidget(self.comboBoxPatient, 2, 1, 1, 1)

        self.labelDate = QLabel(self.frame)
        self.labelDate.setObjectName(u"labelDate")
        self.labelDate.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelDate, 4, 0, 1, 1)

        self.labelStatus = QLabel(self.frame)
        self.labelStatus.setObjectName(u"labelStatus")
        self.labelStatus.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelStatus, 7, 0, 1, 1)

        self.labelTime = QLabel(self.frame)
        self.labelTime.setObjectName(u"labelTime")
        self.labelTime.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelTime, 6, 0, 1, 1)

        self.timeEditTime = QTimeEdit(self.frame)
        self.timeEditTime.setObjectName(u"timeEditTime")
        self.timeEditTime.setMinimumSize(QSize(0, 0))
        self.timeEditTime.setMaximumSize(QSize(16777215, 16777215))
        self.timeEditTime.setStyleSheet(u"")

        self.gridLayout.addWidget(self.timeEditTime, 6, 1, 1, 1)

        self.comboBoxStatus = QComboBox(self.frame)
        self.comboBoxStatus.addItem("")
        self.comboBoxStatus.addItem("")
        self.comboBoxStatus.addItem("")
        self.comboBoxStatus.addItem("")
        self.comboBoxStatus.setObjectName(u"comboBoxStatus")
        self.comboBoxStatus.setEnabled(True)
        self.comboBoxStatus.setMinimumSize(QSize(0, 0))
        self.comboBoxStatus.setMaximumSize(QSize(16777215, 16777215))
        self.comboBoxStatus.setStyleSheet(u"")
        self.comboBoxStatus.setEditable(True)

        self.gridLayout.addWidget(self.comboBoxStatus, 7, 1, 1, 1)

        self.lineEditAppointmentID = QLineEdit(self.frame)
        self.lineEditAppointmentID.setObjectName(u"lineEditAppointmentID")
        self.lineEditAppointmentID.setMinimumSize(QSize(0, 0))
        self.lineEditAppointmentID.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditAppointmentID.setStyleSheet(u"")
        self.lineEditAppointmentID.setReadOnly(True)

        self.gridLayout.addWidget(self.lineEditAppointmentID, 0, 1, 1, 1)


        self.verticalLayout_4.addLayout(self.gridLayout)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.btnAddAppointment = QPushButton(self.frame)
        self.btnAddAppointment.setObjectName(u"btnAddAppointment")
        sizePolicy2.setHeightForWidth(self.btnAddAppointment.sizePolicy().hasHeightForWidth())
        self.btnAddAppointment.setSizePolicy(sizePolicy2)
        self.btnAddAppointment.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.btnAddAppointment)

        self.btnUpdateAppointment = QPushButton(self.frame)
        self.btnUpdateAppointment.setObjectName(u"btnUpdateAppointment")
        sizePolicy2.setHeightForWidth(self.btnUpdateAppointment.sizePolicy().hasHeightForWidth())
        self.btnUpdateAppointment.setSizePolicy(sizePolicy2)
        self.btnUpdateAppointment.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.btnUpdateAppointment)

        self.btnDeleteAppointment = QPushButton(self.frame)
        self.btnDeleteAppointment.setObjectName(u"btnDeleteAppointment")
        sizePolicy2.setHeightForWidth(self.btnDeleteAppointment.sizePolicy().hasHeightForWidth())
        self.btnDeleteAppointment.setSizePolicy(sizePolicy2)
        self.btnDeleteAppointment.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.btnDeleteAppointment)

        self.btnClearAppointment = QPushButton(self.frame)
        self.btnClearAppointment.setObjectName(u"btnClearAppointment")
        sizePolicy2.setHeightForWidth(self.btnClearAppointment.sizePolicy().hasHeightForWidth())
        self.btnClearAppointment.setSizePolicy(sizePolicy2)
        self.btnClearAppointment.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.btnClearAppointment)


        self.verticalLayout_4.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.labelSearchAppointment = QLabel(self.frame)
        self.labelSearchAppointment.setObjectName(u"labelSearchAppointment")
        self.labelSearchAppointment.setStyleSheet(u"")

        self.horizontalLayout_3.addWidget(self.labelSearchAppointment)

        self.lineEditSearchAppointment = QLineEdit(self.frame)
        self.lineEditSearchAppointment.setObjectName(u"lineEditSearchAppointment")
        self.lineEditSearchAppointment.setMinimumSize(QSize(0, 0))
        self.lineEditSearchAppointment.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditSearchAppointment.setStyleSheet(u"")

        self.horizontalLayout_3.addWidget(self.lineEditSearchAppointment)

        self.btnSearchAppointment = QPushButton(self.frame)
        self.btnSearchAppointment.setObjectName(u"btnSearchAppointment")
        self.btnSearchAppointment.setStyleSheet(u"")

        self.horizontalLayout_3.addWidget(self.btnSearchAppointment)


        self.verticalLayout_4.addLayout(self.horizontalLayout_3)

        self.frameTableWidget = QFrame(self.frame)
        self.frameTableWidget.setObjectName(u"frameTableWidget")
        self.frameTableWidget.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameTableWidget.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frameTableWidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.tableWidgetAppointment = QTableWidget(self.frameTableWidget)
        if (self.tableWidgetAppointment.columnCount() < 6):
            self.tableWidgetAppointment.setColumnCount(6)
        font = QFont()
        font.setBold(True)
        __qtablewidgetitem = QTableWidgetItem()
        __qtablewidgetitem.setFont(font);
        self.tableWidgetAppointment.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        __qtablewidgetitem1.setFont(font);
        self.tableWidgetAppointment.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        __qtablewidgetitem2.setFont(font);
        self.tableWidgetAppointment.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        __qtablewidgetitem3.setFont(font);
        self.tableWidgetAppointment.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        __qtablewidgetitem4.setFont(font);
        self.tableWidgetAppointment.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        __qtablewidgetitem5.setFont(font);
        self.tableWidgetAppointment.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tableWidgetAppointment.setObjectName(u"tableWidgetAppointment")
        sizePolicy.setHeightForWidth(self.tableWidgetAppointment.sizePolicy().hasHeightForWidth())
        self.tableWidgetAppointment.setSizePolicy(sizePolicy)
        self.tableWidgetAppointment.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.verticalLayout_3.addWidget(self.tableWidgetAppointment)


        self.verticalLayout_4.addWidget(self.frameTableWidget)


        self.verticalLayout_2.addWidget(self.frame, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout.addWidget(self.scrollArea)


        self.retranslateUi(AppointmentManagementForm)

        QMetaObject.connectSlotsByName(AppointmentManagementForm)
    # setupUi

    def retranslateUi(self, AppointmentManagementForm):
        AppointmentManagementForm.setWindowTitle(QCoreApplication.translate("AppointmentManagementForm", u"HMS - (Appointment Management)", None))
        self.labelAppointmentManagement.setText(QCoreApplication.translate("AppointmentManagementForm", u"Appointments Management:", None))
        self.labelAppointment.setText("")
        self.labelDoctor.setText(QCoreApplication.translate("AppointmentManagementForm", u"Doctor:", None))
        self.labelAppointmentID.setText(QCoreApplication.translate("AppointmentManagementForm", u"Appointment-ID:", None))
        self.labelPatient.setText(QCoreApplication.translate("AppointmentManagementForm", u"Patient:", None))
        self.labelDate.setText(QCoreApplication.translate("AppointmentManagementForm", u"Date:", None))
        self.labelStatus.setText(QCoreApplication.translate("AppointmentManagementForm", u"Status:", None))
        self.labelTime.setText(QCoreApplication.translate("AppointmentManagementForm", u"Time:", None))
        self.comboBoxStatus.setItemText(0, QCoreApplication.translate("AppointmentManagementForm", u"Scheduled", None))
        self.comboBoxStatus.setItemText(1, QCoreApplication.translate("AppointmentManagementForm", u"Completed", None))
        self.comboBoxStatus.setItemText(2, QCoreApplication.translate("AppointmentManagementForm", u"Cancelled", None))
        self.comboBoxStatus.setItemText(3, QCoreApplication.translate("AppointmentManagementForm", u"Rescheduled", None))

        self.btnAddAppointment.setText(QCoreApplication.translate("AppointmentManagementForm", u"Add", None))
        self.btnUpdateAppointment.setText(QCoreApplication.translate("AppointmentManagementForm", u"Update", None))
        self.btnDeleteAppointment.setText(QCoreApplication.translate("AppointmentManagementForm", u"Delete", None))
        self.btnClearAppointment.setText(QCoreApplication.translate("AppointmentManagementForm", u"Clear", None))
        self.labelSearchAppointment.setText(QCoreApplication.translate("AppointmentManagementForm", u"Search Appointments:", None))
        self.lineEditSearchAppointment.setPlaceholderText(QCoreApplication.translate("AppointmentManagementForm", u"By Appointment-ID / Patient or Doctor Name / Date", None))
        self.btnSearchAppointment.setText(QCoreApplication.translate("AppointmentManagementForm", u"Search", None))
        ___qtablewidgetitem = self.tableWidgetAppointment.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("AppointmentManagementForm", u"Appointment ID", None));
        ___qtablewidgetitem1 = self.tableWidgetAppointment.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("AppointmentManagementForm", u"Patient", None));
        ___qtablewidgetitem2 = self.tableWidgetAppointment.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("AppointmentManagementForm", u"Doctor", None));
        ___qtablewidgetitem3 = self.tableWidgetAppointment.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("AppointmentManagementForm", u"Date", None));
        ___qtablewidgetitem4 = self.tableWidgetAppointment.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("AppointmentManagementForm", u"Time", None));
        ___qtablewidgetitem5 = self.tableWidgetAppointment.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("AppointmentManagementForm", u"Status", None));
    # retranslateUi

