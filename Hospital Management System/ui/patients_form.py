# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'patients_form.ui'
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
    QTableWidget, QTableWidgetItem, QTextEdit, QVBoxLayout,
    QWidget)
import ui.resource_rc as resource_rc

class Ui_PatientsForm(object):
    def setupUi(self, PatientsForm):
        if not PatientsForm.objectName():
            PatientsForm.setObjectName(u"PatientsForm")
        PatientsForm.resize(818, 1224)
        PatientsForm.setMinimumSize(QSize(0, 0))
        PatientsForm.setStyleSheet(u"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"1) Background Gradient\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QWidget#PatientsForm {\n"
"    background: qradialgradient(\n"
"        cx:0.5, cy:0.5, radius:0.8,\n"
"        fx:0.5, fy:0.5,\n"
"        stop:0 #ffffff, stop:1 #e0f7fa\n"
"    );\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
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
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"3) Section Title (\u201cPatient Details\u201d)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelPatientDetails {\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 24pt;\n"
"    color: #0078d7;\n"
"    margin-bottom: 12px;\n"
"    font-weight: 700;\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"4) Form Labels & Inputs\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel {\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"    color: #333333;\n"
"    padding-right: 6px;\n"
"}\n"
"\n"
"QLineEdit, QComboBox, QTextEdit, QDateEdit {\n"
"    background-color: #fbfcff;\n"
"    border: 1px solid #ccddee;\n"
"    border-radius: 8px;\n"
"    padding: 8px 10px;\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"    transition: border 200ms ease, back"
                        "ground 200ms ease;\n"
"}\n"
"\n"
"QLineEdit:focus, QComboBox:focus, QTextEdit:focus, QDateEdit:focus {\n"
"    border: 1px solid #0078d7;\n"
"    background: #eef5ff;\n"
"}\n"
"\n"
"/* Placeholder text styling */\n"
"QLineEdit[placeholderText], QTextEdit[placeholderText] {\n"
"    color: #999999;\n"
"    font-style: italic;\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"5) Image Card\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelPatientImage {\n"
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
"QLabel#labelPatientImage:hover {\n"
"    box-shadow: 0 12px 24px rgba(0,0,0,0.16);\n"
"    transform: translateY(-4px);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"6) Action Buttons (Blue Accent)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton#btnAddPatient,\n"
"QPushButton#btnUpdatePatient,\n"
"QPushButton#btnClearPatient,\n"
"QPushButton#btnSearchPatient {\n"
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
"QPushButton#btnAddPatient:hover,\n"
"QPushButton#btnUpdatePatient:hover,\n"
"QPushButton#btnClearPatient:hover,\n"
"QPushButton#btn"
                        "SearchPatient:hover {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #005fa1, stop:1 #004377\n"
"    );\n"
"    transform: translateY(-2px);\n"
"}\n"
"QPushButton#btnAddPatient:pressed,\n"
"QPushButton#btnUpdatePatient:pressed,\n"
"QPushButton#btnClearPatient:pressed,\n"
"QPushButton#btnSearchPatient:pressed {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #004377, stop:1 #002f5b\n"
"    );\n"
"    transform: translateY(0px);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"7) Delete Button (Red Accent)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton#btnDeletePatient {\n"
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
"QPushButton#btnDeletePatient:hover {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #b71c1c, stop:1 #7f0000\n"
"    );\n"
"    transform: translateY(-2px);\n"
"}\n"
"QPushButton#btnDeletePatient:pressed {\n"
"    background: qlineargradient(\n"
""
                        "        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #7f0000, stop:1 #4a0000\n"
"    );\n"
"    transform: translateY(0px);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"8) Data Table Styling\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QTableWidget#tableWidgetPatient {\n"
"    background-color: #ffffff;\n"
"    alternate-background-color: #f0f6ff;\n"
"    gridline-color: #ddeeff;\n"
" "
                        "   selection-background-color: #e1edff;\n"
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
"9) ScrollArea Scrollbar (Minimalist)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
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
        self.verticalLayout_2 = QVBoxLayout(PatientsForm)
        self.verticalLayout_2.setSpacing(6)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(9, 9, 9, 9)
        self.scrollArea = QScrollArea(PatientsForm)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setMinimumSize(QSize(0, 0))
        self.scrollArea.setMaximumSize(QSize(16777215, 16777215))
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 790, 1240))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.scrollAreaWidgetContents.sizePolicy().hasHeightForWidth())
        self.scrollAreaWidgetContents.setSizePolicy(sizePolicy)
        self.scrollAreaWidgetContents.setMinimumSize(QSize(0, 0))
        self.scrollAreaWidgetContents.setMaximumSize(QSize(16777215, 16777215))
        self.verticalLayout = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(20, 20, 20, 20)
        self.frame = QFrame(self.scrollAreaWidgetContents)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(750, 1200))
        self.frame.setMaximumSize(QSize(750, 1200))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame)
        self.verticalLayout_3.setSpacing(12)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.labelPatientDetails = QLabel(self.frame)
        self.labelPatientDetails.setObjectName(u"labelPatientDetails")
        self.labelPatientDetails.setStyleSheet(u"")
        self.labelPatientDetails.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.labelPatientDetails)

        self.labelPatientImage = QLabel(self.frame)
        self.labelPatientImage.setObjectName(u"labelPatientImage")
        self.labelPatientImage.setStyleSheet(u"image: url(:/ui/images/images/patients.png);")

        self.horizontalLayout_2.addWidget(self.labelPatientImage)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)

        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.lineEditEmail = QLineEdit(self.frame)
        self.lineEditEmail.setObjectName(u"lineEditEmail")
        self.lineEditEmail.setMinimumSize(QSize(0, 0))
        self.lineEditEmail.setStyleSheet(u"")
        self.lineEditEmail.setMaxLength(100)

        self.gridLayout_2.addWidget(self.lineEditEmail, 6, 1, 1, 1)

        self.labelFullName = QLabel(self.frame)
        self.labelFullName.setObjectName(u"labelFullName")
        self.labelFullName.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.labelFullName, 2, 0, 1, 1)

        self.textEditAddress = QTextEdit(self.frame)
        self.textEditAddress.setObjectName(u"textEditAddress")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.textEditAddress.sizePolicy().hasHeightForWidth())
        self.textEditAddress.setSizePolicy(sizePolicy1)
        self.textEditAddress.setMinimumSize(QSize(0, 0))
        self.textEditAddress.setMaximumSize(QSize(16777215, 16777215))
        self.textEditAddress.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.textEditAddress, 4, 1, 1, 1)

        self.comboBoxGender = QComboBox(self.frame)
        self.comboBoxGender.addItem("")
        self.comboBoxGender.addItem("")
        self.comboBoxGender.addItem("")
        self.comboBoxGender.setObjectName(u"comboBoxGender")
        self.comboBoxGender.setMinimumSize(QSize(0, 0))
        self.comboBoxGender.setMaximumSize(QSize(16777215, 16777215))
        self.comboBoxGender.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.comboBoxGender, 7, 1, 1, 1)

        self.labelDateOfAdmission = QLabel(self.frame)
        self.labelDateOfAdmission.setObjectName(u"labelDateOfAdmission")
        self.labelDateOfAdmission.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.labelDateOfAdmission, 8, 0, 1, 1)

        self.dateEditDateOfAdmission = QDateEdit(self.frame)
        self.dateEditDateOfAdmission.setObjectName(u"dateEditDateOfAdmission")
        self.dateEditDateOfAdmission.setMinimumSize(QSize(0, 0))
        self.dateEditDateOfAdmission.setMaximumSize(QSize(16777215, 16777215))
        self.dateEditDateOfAdmission.setStyleSheet(u"")
        self.dateEditDateOfAdmission.setCalendarPopup(True)

        self.gridLayout_2.addWidget(self.dateEditDateOfAdmission, 8, 1, 1, 1)

        self.lineEditFullName = QLineEdit(self.frame)
        self.lineEditFullName.setObjectName(u"lineEditFullName")
        self.lineEditFullName.setMinimumSize(QSize(0, 0))
        self.lineEditFullName.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.lineEditFullName, 2, 1, 1, 1)

        self.labelPatientID = QLabel(self.frame)
        self.labelPatientID.setObjectName(u"labelPatientID")
        self.labelPatientID.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.labelPatientID, 0, 0, 1, 1)

        self.lineEditPatientID = QLineEdit(self.frame)
        self.lineEditPatientID.setObjectName(u"lineEditPatientID")
        self.lineEditPatientID.setMinimumSize(QSize(0, 0))
        self.lineEditPatientID.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditPatientID.setStyleSheet(u"")
        self.lineEditPatientID.setReadOnly(True)

        self.gridLayout_2.addWidget(self.lineEditPatientID, 0, 1, 1, 1)

        self.labelEmail = QLabel(self.frame)
        self.labelEmail.setObjectName(u"labelEmail")
        self.labelEmail.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.labelEmail, 6, 0, 1, 1)

        self.lineEditContactNo = QLineEdit(self.frame)
        self.lineEditContactNo.setObjectName(u"lineEditContactNo")
        self.lineEditContactNo.setMinimumSize(QSize(0, 0))
        self.lineEditContactNo.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.lineEditContactNo, 3, 1, 1, 1)

        self.labelGender = QLabel(self.frame)
        self.labelGender.setObjectName(u"labelGender")
        self.labelGender.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.labelGender, 7, 0, 1, 1)

        self.labelContactNo = QLabel(self.frame)
        self.labelContactNo.setObjectName(u"labelContactNo")
        self.labelContactNo.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.labelContactNo, 3, 0, 1, 1)

        self.labelAddress = QLabel(self.frame)
        self.labelAddress.setObjectName(u"labelAddress")
        self.labelAddress.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.labelAddress, 4, 0, 1, 1)


        self.verticalLayout_3.addLayout(self.gridLayout_2)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setSpacing(15)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.btnAddPatient = QPushButton(self.frame)
        self.btnAddPatient.setObjectName(u"btnAddPatient")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.btnAddPatient.sizePolicy().hasHeightForWidth())
        self.btnAddPatient.setSizePolicy(sizePolicy2)
        self.btnAddPatient.setStyleSheet(u"")

        self.horizontalLayout_5.addWidget(self.btnAddPatient)

        self.btnUpdatePatient = QPushButton(self.frame)
        self.btnUpdatePatient.setObjectName(u"btnUpdatePatient")
        sizePolicy2.setHeightForWidth(self.btnUpdatePatient.sizePolicy().hasHeightForWidth())
        self.btnUpdatePatient.setSizePolicy(sizePolicy2)
        self.btnUpdatePatient.setStyleSheet(u"")

        self.horizontalLayout_5.addWidget(self.btnUpdatePatient)

        self.btnDeletePatient = QPushButton(self.frame)
        self.btnDeletePatient.setObjectName(u"btnDeletePatient")
        sizePolicy2.setHeightForWidth(self.btnDeletePatient.sizePolicy().hasHeightForWidth())
        self.btnDeletePatient.setSizePolicy(sizePolicy2)
        self.btnDeletePatient.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_5.addWidget(self.btnDeletePatient)

        self.btnClearPatient = QPushButton(self.frame)
        self.btnClearPatient.setObjectName(u"btnClearPatient")
        sizePolicy2.setHeightForWidth(self.btnClearPatient.sizePolicy().hasHeightForWidth())
        self.btnClearPatient.setSizePolicy(sizePolicy2)
        self.btnClearPatient.setStyleSheet(u"")

        self.horizontalLayout_5.addWidget(self.btnClearPatient)


        self.verticalLayout_3.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.labelSearchPatient = QLabel(self.frame)
        self.labelSearchPatient.setObjectName(u"labelSearchPatient")
        self.labelSearchPatient.setStyleSheet(u"")

        self.horizontalLayout_6.addWidget(self.labelSearchPatient)

        self.lineEditSearchPatient = QLineEdit(self.frame)
        self.lineEditSearchPatient.setObjectName(u"lineEditSearchPatient")
        self.lineEditSearchPatient.setMinimumSize(QSize(0, 0))
        self.lineEditSearchPatient.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditSearchPatient.setStyleSheet(u"")

        self.horizontalLayout_6.addWidget(self.lineEditSearchPatient)

        self.btnSearchPatient = QPushButton(self.frame)
        self.btnSearchPatient.setObjectName(u"btnSearchPatient")
        self.btnSearchPatient.setStyleSheet(u"")

        self.horizontalLayout_6.addWidget(self.btnSearchPatient)


        self.verticalLayout_3.addLayout(self.horizontalLayout_6)

        self.frameTableWidget = QFrame(self.frame)
        self.frameTableWidget.setObjectName(u"frameTableWidget")
        self.frameTableWidget.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameTableWidget.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frameTableWidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.tableWidgetPatient = QTableWidget(self.frameTableWidget)
        if (self.tableWidgetPatient.columnCount() < 7):
            self.tableWidgetPatient.setColumnCount(7)
        font = QFont()
        font.setBold(True)
        __qtablewidgetitem = QTableWidgetItem()
        __qtablewidgetitem.setFont(font);
        self.tableWidgetPatient.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        __qtablewidgetitem1.setFont(font);
        self.tableWidgetPatient.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        __qtablewidgetitem2.setFont(font);
        self.tableWidgetPatient.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        __qtablewidgetitem3.setFont(font);
        self.tableWidgetPatient.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        __qtablewidgetitem4.setFont(font);
        self.tableWidgetPatient.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        __qtablewidgetitem5.setFont(font);
        self.tableWidgetPatient.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        __qtablewidgetitem6.setFont(font);
        self.tableWidgetPatient.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        self.tableWidgetPatient.setObjectName(u"tableWidgetPatient")
        self.tableWidgetPatient.setStyleSheet(u"")

        self.verticalLayout_4.addWidget(self.tableWidgetPatient)


        self.verticalLayout_3.addWidget(self.frameTableWidget)


        self.verticalLayout.addWidget(self.frame, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_2.addWidget(self.scrollArea)


        self.retranslateUi(PatientsForm)

        QMetaObject.connectSlotsByName(PatientsForm)
    # setupUi

    def retranslateUi(self, PatientsForm):
        PatientsForm.setWindowTitle(QCoreApplication.translate("PatientsForm", u"HMS - (Patients Form)", None))
        self.labelPatientDetails.setText(QCoreApplication.translate("PatientsForm", u"Patient Details:", None))
        self.labelPatientImage.setText("")
        self.lineEditEmail.setInputMask("")
        self.lineEditEmail.setText("")
        self.lineEditEmail.setPlaceholderText(QCoreApplication.translate("PatientsForm", u"Enter email address here....", None))
        self.labelFullName.setText(QCoreApplication.translate("PatientsForm", u"Full Name:", None))
        self.textEditAddress.setHtml(QCoreApplication.translate("PatientsForm", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI','sans-serif'; font-size:10pt; font-weight:400; font-style:italic;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Segoe UI'; font-size:9pt; font-style:normal;\"><br /></p></body></html>", None))
        self.textEditAddress.setPlaceholderText(QCoreApplication.translate("PatientsForm", u"eg, House# , Street#  , Near , City , Province , Country etc", None))
        self.comboBoxGender.setItemText(0, QCoreApplication.translate("PatientsForm", u"Male", None))
        self.comboBoxGender.setItemText(1, QCoreApplication.translate("PatientsForm", u"Female", None))
        self.comboBoxGender.setItemText(2, QCoreApplication.translate("PatientsForm", u"Others", None))

        self.labelDateOfAdmission.setText(QCoreApplication.translate("PatientsForm", u"Date of Admission:", None))
        self.lineEditFullName.setPlaceholderText(QCoreApplication.translate("PatientsForm", u"Enter your full name", None))
        self.labelPatientID.setText(QCoreApplication.translate("PatientsForm", u"Patient-ID:", None))
        self.labelEmail.setText(QCoreApplication.translate("PatientsForm", u"Email:", None))
        self.lineEditContactNo.setPlaceholderText(QCoreApplication.translate("PatientsForm", u"eg: 0123-456789", None))
        self.labelGender.setText(QCoreApplication.translate("PatientsForm", u"Gender:", None))
        self.labelContactNo.setText(QCoreApplication.translate("PatientsForm", u"Contact No:", None))
        self.labelAddress.setText(QCoreApplication.translate("PatientsForm", u"Address:", None))
        self.btnAddPatient.setText(QCoreApplication.translate("PatientsForm", u"Add", None))
        self.btnUpdatePatient.setText(QCoreApplication.translate("PatientsForm", u"Update", None))
        self.btnDeletePatient.setText(QCoreApplication.translate("PatientsForm", u"Delete", None))
        self.btnClearPatient.setText(QCoreApplication.translate("PatientsForm", u"Clear", None))
        self.labelSearchPatient.setText(QCoreApplication.translate("PatientsForm", u"Search Patient (By Name or ID):", None))
        self.btnSearchPatient.setText(QCoreApplication.translate("PatientsForm", u"Search", None))
        ___qtablewidgetitem = self.tableWidgetPatient.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("PatientsForm", u"Patient ID", None));
        ___qtablewidgetitem1 = self.tableWidgetPatient.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("PatientsForm", u"Full Name", None));
        ___qtablewidgetitem2 = self.tableWidgetPatient.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("PatientsForm", u"Contact No", None));
        ___qtablewidgetitem3 = self.tableWidgetPatient.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("PatientsForm", u"Address", None));
        ___qtablewidgetitem4 = self.tableWidgetPatient.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("PatientsForm", u"Email", None));
        ___qtablewidgetitem5 = self.tableWidgetPatient.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("PatientsForm", u"Gender", None));
        ___qtablewidgetitem6 = self.tableWidgetPatient.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("PatientsForm", u"Admission Date", None));
    # retranslateUi

