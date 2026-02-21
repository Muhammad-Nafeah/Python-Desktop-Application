# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'billing_form.ui'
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
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)
import ui.resource_rc as resource_rc

class Ui_BillingForm(object):
    def setupUi(self, BillingForm):
        if not BillingForm.objectName():
            BillingForm.setObjectName(u"BillingForm")
        BillingForm.resize(818, 583)
        BillingForm.setStyleSheet(u"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  1) Background Gradient\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QWidget#BillingForm {\n"
"    background: qradialgradient(\n"
"        cx:0.5, cy:0.5, radius:0.8,\n"
"        fx:0.5, fy:0.5,\n"
"        stop:0 #ffffff, stop:1 #e0f7fa\n"
"    );\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  2) Floating Card Container\n"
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
"  3) Section Title (\u201cBilling Management\u201d)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelBillingManagement {\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 24pt;\n"
"    color: #0078d7;\n"
"    margin-bottom: 12px;\n"
"    font-weight: 700;\n"
"}\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"3b) Section Title (\u201cBilling Management\u201d)\n"
"    \u2014 bump size & enforce a min-height so it matches the other forms\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelBillingManagement {\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 24pt;         /* same as Doctors/Patients */\n"
"    color: #0078d7;\n"
"    margin-bottom: 12px;\n"
"    font-weight: 700;\n"
"    min-height: 60px;        /* ensure tall enough */\n"
"    qproperty-alignment: 'AlignCent"
                        "er';  /* center-align text */\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"3c) Header Icon (\u201cBilling\u201d image)\n"
"    \u2014 give it a fixed square, centered & contained\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelBilling {\n"
"    min-width: 100px;\n"
"    min-height: 100px;\n"
"    background-color: transparent;\n"
"    background-repeat: no-repeat;\n"
"    ba"
                        "ckground-position: center;\n"
"    background-size: contain;   /* keep aspect ratio */\n"
"    qproperty-alignment: 'AlignCenter';\n"
"}\n"
"\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  4) Form Labels & Inputs\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel {\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"    color: #333333;\n"
"    padding-right: 6px;\n"
""
                        "}\n"
"\n"
"QLineEdit, QComboBox, QDateEdit {\n"
"    background-color: #fbfcff;\n"
"    border: 1px solid #ccddee;\n"
"    border-radius: 8px;\n"
"    padding: 8px 10px;\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"    transition: border 200ms ease, background 200ms ease;\n"
"}\n"
"\n"
"QLineEdit:focus, QComboBox:focus, QDateEdit:focus {\n"
"    border: 1px solid #0078d7;\n"
"    background: #eef5ff;\n"
"}\n"
"\n"
"/* Placeholder text styling */\n"
"QLineEdit[placeholderText], QComboBox[placeholderText] {\n"
"    color: #999999;\n"
"    font-style: italic;\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  5) Action Buttons\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton#btnAddBill,\n"
"QPushButton#btnUpdateBill,\n"
"QPushButton#btnClearBill,\n"
"QPushButton#btnSearchBill,\n"
"QPushButton#btnPrintInvoice {\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 10pt;\n"
"    color: #ffffff;\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #0078d7, stop:1 #005fa1\n"
"    );\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 12px 20px;\n"
"    min-width: 80px;\n"
"    box-shadow: 0 4px 8px rgba(0,0,0,0.1);\n"
"    transition: background 180ms ease, transform 120ms ease;\n"
"}\n"
"QPushButton#btnAddBill:hover,\n"
"QPushButton#btnUpdateBill:hover,\n"
"QPushButton#btnClearBill:hover,\n"
""
                        "QPushButton#btnSearchBill:hover,\n"
"QPushButton#btnPrintInvoice:hover {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #005fa1, stop:1 #004377\n"
"    );\n"
"    transform: translateY(-2px);\n"
"}\n"
"QPushButton#btnAddBill:pressed,\n"
"QPushButton#btnUpdateBill:pressed,\n"
"QPushButton#btnClearBill:pressed,\n"
"QPushButton#btnSearchBill:pressed,\n"
"QPushButton#btnPrintInvoice:pressed {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #004377, stop:1 #002f5b\n"
"    );\n"
"    transform: translateY(0);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  6) Delete Button (Red Accent)\n"
"\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton#btnDeleteBill {\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 10pt;\n"
"    color: #ffffff;\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #d32f2f, stop:1 #b71c1c\n"
"    );\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 12px 20px;\n"
"    min-width: 80px;\n"
"    box-shadow: 0 4px 8px rgba(0,0,0,0.1);\n"
"    transition: background 180ms ease, transform 120ms ease;\n"
"}\n"
"QPushButton#btnDeleteBill:hover {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #b71c1c, stop:1 #7f0000\n"
"    );\n"
"    transform: translateY(-2px);\n"
"}\n"
"Q"
                        "PushButton#btnDeleteBill:pressed {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #7f0000, stop:1 #4a0000\n"
"    );\n"
"    transform: translateY(0);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  7) Data Table Styling\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QTableWidget#tableWidgetBilling {\n"
"    background-color: #ffffff;\n"
"   "
                        " alternate-background-color: #f0f6ff;\n"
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
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  8) ScrollArea Scrollbar\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QScrollBar:vertical {\n"
"    background: transparent;\n"
"    width: 8px;\n"
"    margin: 0;\n"
"}\n"
"QScrollBar::handle:vertical {\n"
"    background: rgba(0,120,215,0.5);\n"
"    border-radius: 4px;\n"
"    min-height: 20px;\n"
"}\n"
"QScrollBar::add-line, QScrollBar::sub-line {\n"
"    height: 0;\n"
"}\n"
"QScrollBar::add-page, QScrollBar::sub-page {\n"
"    background: none;\n"
"}\n"
"")
        self.verticalLayout = QVBoxLayout(BillingForm)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.scrollArea = QScrollArea(BillingForm)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setMinimumSize(QSize(0, 0))
        self.scrollArea.setMaximumSize(QSize(16777215, 16777215))
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, -193, 790, 1240))
        self.scrollAreaWidgetContents.setMinimumSize(QSize(0, 0))
        self.scrollAreaWidgetContents.setMaximumSize(QSize(16777215, 16777215))
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setSpacing(20)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 20, 0, 20)
        self.frame = QFrame(self.scrollAreaWidgetContents)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(750, 1200))
        self.frame.setMaximumSize(QSize(750, 1200))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame)
        self.verticalLayout_4.setSpacing(20)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.labelBillingManagement = QLabel(self.frame)
        self.labelBillingManagement.setObjectName(u"labelBillingManagement")
        self.labelBillingManagement.setStyleSheet(u"")
        self.labelBillingManagement.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout.addWidget(self.labelBillingManagement)

        self.labelBilling = QLabel(self.frame)
        self.labelBilling.setObjectName(u"labelBilling")
        self.labelBilling.setStyleSheet(u"image: url(:/ui/images/images/billing.png);")

        self.horizontalLayout.addWidget(self.labelBilling)


        self.verticalLayout_4.addLayout(self.horizontalLayout)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setVerticalSpacing(15)
        self.labelTotalAmount = QLabel(self.frame)
        self.labelTotalAmount.setObjectName(u"labelTotalAmount")
        self.labelTotalAmount.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelTotalAmount, 8, 0, 1, 1)

        self.lineEditTotalAmount = QLineEdit(self.frame)
        self.lineEditTotalAmount.setObjectName(u"lineEditTotalAmount")
        self.lineEditTotalAmount.setMinimumSize(QSize(0, 0))
        self.lineEditTotalAmount.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditTotalAmount.setStyleSheet(u"")

        self.gridLayout.addWidget(self.lineEditTotalAmount, 8, 2, 1, 1)

        self.dateEditDateOfBilling = QDateEdit(self.frame)
        self.dateEditDateOfBilling.setObjectName(u"dateEditDateOfBilling")
        self.dateEditDateOfBilling.setMinimumSize(QSize(0, 0))
        self.dateEditDateOfBilling.setMaximumSize(QSize(16777215, 16777215))
        self.dateEditDateOfBilling.setStyleSheet(u"")

        self.gridLayout.addWidget(self.dateEditDateOfBilling, 4, 2, 1, 1)

        self.labelAppointmentID = QLabel(self.frame)
        self.labelAppointmentID.setObjectName(u"labelAppointmentID")
        self.labelAppointmentID.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelAppointmentID, 2, 0, 1, 1)

        self.comboBoxAppointmentID = QComboBox(self.frame)
        self.comboBoxAppointmentID.setObjectName(u"comboBoxAppointmentID")
        self.comboBoxAppointmentID.setMinimumSize(QSize(0, 0))
        self.comboBoxAppointmentID.setMaximumSize(QSize(16777215, 16777215))
        self.comboBoxAppointmentID.setStyleSheet(u"")

        self.gridLayout.addWidget(self.comboBoxAppointmentID, 2, 2, 1, 1)

        self.lineEditMedicineCharges = QLineEdit(self.frame)
        self.lineEditMedicineCharges.setObjectName(u"lineEditMedicineCharges")
        self.lineEditMedicineCharges.setMinimumSize(QSize(0, 0))
        self.lineEditMedicineCharges.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditMedicineCharges.setStyleSheet(u"")

        self.gridLayout.addWidget(self.lineEditMedicineCharges, 7, 2, 1, 1)

        self.labelMedicineCharges = QLabel(self.frame)
        self.labelMedicineCharges.setObjectName(u"labelMedicineCharges")
        self.labelMedicineCharges.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelMedicineCharges, 7, 0, 1, 1)

        self.labelLabCharges = QLabel(self.frame)
        self.labelLabCharges.setObjectName(u"labelLabCharges")
        self.labelLabCharges.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelLabCharges, 6, 0, 1, 1)

        self.labelBillingID = QLabel(self.frame)
        self.labelBillingID.setObjectName(u"labelBillingID")
        self.labelBillingID.setMinimumSize(QSize(100, 0))
        self.labelBillingID.setMaximumSize(QSize(100, 16777215))
        self.labelBillingID.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelBillingID, 0, 0, 1, 1)

        self.labelConsultationFee = QLabel(self.frame)
        self.labelConsultationFee.setObjectName(u"labelConsultationFee")
        self.labelConsultationFee.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelConsultationFee, 5, 0, 1, 1)

        self.lineEditBillingID = QLineEdit(self.frame)
        self.lineEditBillingID.setObjectName(u"lineEditBillingID")
        self.lineEditBillingID.setMinimumSize(QSize(0, 0))
        self.lineEditBillingID.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditBillingID.setStyleSheet(u"")
        self.lineEditBillingID.setReadOnly(True)

        self.gridLayout.addWidget(self.lineEditBillingID, 0, 2, 1, 1)

        self.comboBoxStatus = QComboBox(self.frame)
        self.comboBoxStatus.addItem("")
        self.comboBoxStatus.addItem("")
        self.comboBoxStatus.addItem("")
        self.comboBoxStatus.setObjectName(u"comboBoxStatus")
        self.comboBoxStatus.setMinimumSize(QSize(0, 0))
        self.comboBoxStatus.setMaximumSize(QSize(16777215, 16777215))
        self.comboBoxStatus.setStyleSheet(u"")

        self.gridLayout.addWidget(self.comboBoxStatus, 9, 2, 1, 1)

        self.lineEditConsultationFee = QLineEdit(self.frame)
        self.lineEditConsultationFee.setObjectName(u"lineEditConsultationFee")
        self.lineEditConsultationFee.setMinimumSize(QSize(0, 0))
        self.lineEditConsultationFee.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditConsultationFee.setStyleSheet(u"")

        self.gridLayout.addWidget(self.lineEditConsultationFee, 5, 2, 1, 1)

        self.labelDateOfBilling = QLabel(self.frame)
        self.labelDateOfBilling.setObjectName(u"labelDateOfBilling")
        self.labelDateOfBilling.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelDateOfBilling, 4, 0, 1, 1)

        self.lineEditLabCharges = QLineEdit(self.frame)
        self.lineEditLabCharges.setObjectName(u"lineEditLabCharges")
        self.lineEditLabCharges.setMinimumSize(QSize(0, 0))
        self.lineEditLabCharges.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditLabCharges.setStyleSheet(u"")

        self.gridLayout.addWidget(self.lineEditLabCharges, 6, 2, 1, 1)

        self.labelStatus = QLabel(self.frame)
        self.labelStatus.setObjectName(u"labelStatus")
        self.labelStatus.setStyleSheet(u"")

        self.gridLayout.addWidget(self.labelStatus, 9, 0, 1, 1)


        self.verticalLayout_4.addLayout(self.gridLayout)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setSpacing(15)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.btnAddBill = QPushButton(self.frame)
        self.btnAddBill.setObjectName(u"btnAddBill")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.btnAddBill.sizePolicy().hasHeightForWidth())
        self.btnAddBill.setSizePolicy(sizePolicy)
        self.btnAddBill.setMinimumSize(QSize(120, 0))
        self.btnAddBill.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.btnAddBill)

        self.btnUpdateBill = QPushButton(self.frame)
        self.btnUpdateBill.setObjectName(u"btnUpdateBill")
        sizePolicy.setHeightForWidth(self.btnUpdateBill.sizePolicy().hasHeightForWidth())
        self.btnUpdateBill.setSizePolicy(sizePolicy)
        self.btnUpdateBill.setMinimumSize(QSize(120, 0))
        self.btnUpdateBill.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.btnUpdateBill)

        self.btnDeleteBill = QPushButton(self.frame)
        self.btnDeleteBill.setObjectName(u"btnDeleteBill")
        sizePolicy.setHeightForWidth(self.btnDeleteBill.sizePolicy().hasHeightForWidth())
        self.btnDeleteBill.setSizePolicy(sizePolicy)
        self.btnDeleteBill.setMinimumSize(QSize(120, 0))
        self.btnDeleteBill.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.btnDeleteBill)

        self.btnClearBill = QPushButton(self.frame)
        self.btnClearBill.setObjectName(u"btnClearBill")
        sizePolicy.setHeightForWidth(self.btnClearBill.sizePolicy().hasHeightForWidth())
        self.btnClearBill.setSizePolicy(sizePolicy)
        self.btnClearBill.setMinimumSize(QSize(120, 0))
        self.btnClearBill.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.btnClearBill)

        self.btnPrintInvoice = QPushButton(self.frame)
        self.btnPrintInvoice.setObjectName(u"btnPrintInvoice")
        sizePolicy.setHeightForWidth(self.btnPrintInvoice.sizePolicy().hasHeightForWidth())
        self.btnPrintInvoice.setSizePolicy(sizePolicy)
        self.btnPrintInvoice.setMinimumSize(QSize(120, 0))
        self.btnPrintInvoice.setStyleSheet(u"")

        self.horizontalLayout_4.addWidget(self.btnPrintInvoice)


        self.verticalLayout_4.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setSpacing(15)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.labelSearchBill = QLabel(self.frame)
        self.labelSearchBill.setObjectName(u"labelSearchBill")
        self.labelSearchBill.setStyleSheet(u"")

        self.horizontalLayout_3.addWidget(self.labelSearchBill)

        self.lineEditSearchBill = QLineEdit(self.frame)
        self.lineEditSearchBill.setObjectName(u"lineEditSearchBill")
        self.lineEditSearchBill.setMinimumSize(QSize(0, 0))
        self.lineEditSearchBill.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditSearchBill.setStyleSheet(u"")

        self.horizontalLayout_3.addWidget(self.lineEditSearchBill)

        self.btnSearchBill = QPushButton(self.frame)
        self.btnSearchBill.setObjectName(u"btnSearchBill")
        sizePolicy.setHeightForWidth(self.btnSearchBill.sizePolicy().hasHeightForWidth())
        self.btnSearchBill.setSizePolicy(sizePolicy)
        self.btnSearchBill.setMinimumSize(QSize(120, 0))
        self.btnSearchBill.setStyleSheet(u"")

        self.horizontalLayout_3.addWidget(self.btnSearchBill)


        self.verticalLayout_4.addLayout(self.horizontalLayout_3)

        self.frameTableWidget = QFrame(self.frame)
        self.frameTableWidget.setObjectName(u"frameTableWidget")
        self.frameTableWidget.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameTableWidget.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frameTableWidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.tableWidgetBilling = QTableWidget(self.frameTableWidget)
        if (self.tableWidgetBilling.columnCount() < 10):
            self.tableWidgetBilling.setColumnCount(10)
        font = QFont()
        font.setBold(True)
        __qtablewidgetitem = QTableWidgetItem()
        __qtablewidgetitem.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        __qtablewidgetitem1.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        __qtablewidgetitem2.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        __qtablewidgetitem3.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        __qtablewidgetitem4.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        __qtablewidgetitem5.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        __qtablewidgetitem6.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        __qtablewidgetitem7.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        __qtablewidgetitem8.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(8, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        __qtablewidgetitem9.setFont(font);
        self.tableWidgetBilling.setHorizontalHeaderItem(9, __qtablewidgetitem9)
        self.tableWidgetBilling.setObjectName(u"tableWidgetBilling")
        self.tableWidgetBilling.setStyleSheet(u"")

        self.verticalLayout_3.addWidget(self.tableWidgetBilling)


        self.verticalLayout_4.addWidget(self.frameTableWidget)


        self.verticalLayout_2.addWidget(self.frame, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout.addWidget(self.scrollArea)


        self.retranslateUi(BillingForm)

        QMetaObject.connectSlotsByName(BillingForm)
    # setupUi

    def retranslateUi(self, BillingForm):
        BillingForm.setWindowTitle(QCoreApplication.translate("BillingForm", u"HMS - (Billing Management)", None))
        self.labelBillingManagement.setText(QCoreApplication.translate("BillingForm", u"Billing Management:", None))
        self.labelBilling.setText("")
        self.labelTotalAmount.setText(QCoreApplication.translate("BillingForm", u"Total Amount:", None))
        self.labelAppointmentID.setText(QCoreApplication.translate("BillingForm", u"Appointment-ID", None))
        self.labelMedicineCharges.setText(QCoreApplication.translate("BillingForm", u"Medicine Charges:", None))
        self.labelLabCharges.setText(QCoreApplication.translate("BillingForm", u"Lab Charges:", None))
        self.labelBillingID.setText(QCoreApplication.translate("BillingForm", u"Billing-ID:", None))
        self.labelConsultationFee.setText(QCoreApplication.translate("BillingForm", u"Consultation Fee:", None))
        self.comboBoxStatus.setItemText(0, QCoreApplication.translate("BillingForm", u"Paid", None))
        self.comboBoxStatus.setItemText(1, QCoreApplication.translate("BillingForm", u"Unpaid", None))
        self.comboBoxStatus.setItemText(2, QCoreApplication.translate("BillingForm", u"Pending", None))

        self.labelDateOfBilling.setText(QCoreApplication.translate("BillingForm", u"Date of Billing:", None))
        self.labelStatus.setText(QCoreApplication.translate("BillingForm", u"Status:", None))
        self.btnAddBill.setText(QCoreApplication.translate("BillingForm", u"Add", None))
        self.btnUpdateBill.setText(QCoreApplication.translate("BillingForm", u"Update", None))
        self.btnDeleteBill.setText(QCoreApplication.translate("BillingForm", u"Delete", None))
        self.btnClearBill.setText(QCoreApplication.translate("BillingForm", u"Clear", None))
        self.btnPrintInvoice.setText(QCoreApplication.translate("BillingForm", u"Print Invoice", None))
        self.labelSearchBill.setText(QCoreApplication.translate("BillingForm", u"Search Bills:", None))
        self.lineEditSearchBill.setPlaceholderText(QCoreApplication.translate("BillingForm", u"By Billing-ID / Patient or Doctor Name / Date", None))
        self.btnSearchBill.setText(QCoreApplication.translate("BillingForm", u"Search", None))
        ___qtablewidgetitem = self.tableWidgetBilling.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("BillingForm", u"Billing-ID", None));
        ___qtablewidgetitem1 = self.tableWidgetBilling.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("BillingForm", u"Patient Name", None));
        ___qtablewidgetitem2 = self.tableWidgetBilling.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("BillingForm", u"Doctor Name", None));
        ___qtablewidgetitem3 = self.tableWidgetBilling.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("BillingForm", u"Appointment-ID", None));
        ___qtablewidgetitem4 = self.tableWidgetBilling.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("BillingForm", u"Billing Date", None));
        ___qtablewidgetitem5 = self.tableWidgetBilling.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("BillingForm", u"Consultation Fee", None));
        ___qtablewidgetitem6 = self.tableWidgetBilling.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("BillingForm", u"Lab Charges", None));
        ___qtablewidgetitem7 = self.tableWidgetBilling.horizontalHeaderItem(7)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("BillingForm", u"Medical Charges", None));
        ___qtablewidgetitem8 = self.tableWidgetBilling.horizontalHeaderItem(8)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("BillingForm", u"Total Amount", None));
        ___qtablewidgetitem9 = self.tableWidgetBilling.horizontalHeaderItem(9)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("BillingForm", u"Status", None));
    # retranslateUi

