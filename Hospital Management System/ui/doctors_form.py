# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'doctors_form.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QScrollArea, QSizePolicy, QSpinBox,
    QTableWidget, QTableWidgetItem, QTextEdit, QVBoxLayout,
    QWidget)
import ui.resource_rc as resource_rc

class Ui_doctorsForm(object):
    def setupUi(self, doctorsForm):
        if not doctorsForm.objectName():
            doctorsForm.setObjectName(u"doctorsForm")
        doctorsForm.resize(1284, 1183)
        doctorsForm.setStyleSheet(u"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"1) Background Gradient\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QWidget#doctorsForm {\n"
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
"3) Section Title (\u201cDoctor Details\u201d)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelDoctorDetails {\n"
"    font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 24pt;\n"
"    color: #0078d7;\n"
"    margin-bottom: 12px;\n"
"    font-weight:700;\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"4) Form Labels & Inputs\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel {\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"    color: #333333;\n"
"    padding-right: 6px;\n"
"}\n"
"\n"
"QLineEdit, QComboBox, QTextEdit, QSpinBox {\n"
"    background-color: #fbfcff;\n"
"    border: 1px solid #ccddee;\n"
"    border-radius: 8px;\n"
"    padding: 8px 10px;\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"    transition: border 200ms ease, background "
                        "200ms ease;\n"
"}\n"
"\n"
"QLineEdit:focus, QComboBox:focus, QTextEdit:focus {\n"
"    border: 1px solid #0078d7;\n"
"    background: #eef5ff;\n"
"}\n"
"\n"
"/* Placeholder text styling */\n"
"QLineEdit[placeholderText], QTextEdit[placeholderText] {\n"
"    color: #999999;\n"
"    font-style: italic;\n"
"}\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  Add / Update / Clear / Search Buttons (Blue Accent)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton#btnAddDoctor,\n"
"QPushButton#btnUpdateDoctor,\n"
"QPushButton#btnClearDoctor,\n"
"QPushButton#btnSearchDoctor {\n"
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
"QPushButton#btnAddDoctor:hover,\n"
"QPushButton#btnUpdateDoctor:hover,\n"
"QPushButton#btnClearDoctor:hover,\n"
"QPushButton#btnSearchDoctor:hover {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #005fa1, stop:1 #004377\n"
"    );\n"
"    transform: translateY(-2px);\n"
"}\n"
"QPushButton#btnAddDoctor:pressed,\n"
"QPushButton#btnUpdateDoctor:pres"
                        "sed,\n"
"QPushButton#btnClearDoctor:pressed,\n"
"QPushButton#btnSearchDoctor:pressed {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #004377, stop:1 #002f5b\n"
"    );\n"
"    transform: translateY(0px);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  Delete Button (Red Accent)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton#btnDe"
                        "leteDoctor {\n"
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
"QPushButton#btnDeleteDoctor:hover {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #b71c1c, stop:1 #7f0000\n"
"    );\n"
"    transform: translateY(-2px);\n"
"}\n"
"QPushButton#btnDeleteDoctor:pressed {\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #7f0000, stop:1 #4a0000\n"
"    );\n"
"    transform: translateY(0px);\n"
"}\n"
"\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"6) Data Table Styling\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QTableWidget {\n"
"    background-color: #ffffff;\n"
"    alternate-background-color: #f0f6ff;\n"
"    gridline-color: #ddeeff;\n"
"    selection-background-color: #e1edff;\n"
"    selection-color: #000000;\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #0078d7;\n"
"    color: white;\n"
"    padding: 6px;\n"
"    border: none;\n"
" "
                        "   font-family: \"Segoe UI Semibold\", sans-serif;\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"QTableWidget::item {\n"
"    padding: 4px;\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: #c6dbff;\n"
"    color: #000000;\n"
"}\n"
"\n"
"/* Remove default focus rectangle */\n"
"QTableWidget:focus {\n"
"    outline: none;\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"7) ScrollArea Scrollbar (lighter, minimalist)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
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
"\n"
"QLabel#labelDoctorImage {\n"
"    /* make the box reasonably large */\n"
"    min-width: 100px;\n"
"    min-height: 100px;\n"
"\n"
"    /* white card background with subtle border & rounding */\n"
"    background-color: #ffffff;\n"
"    border: 1px solid rgba(0,0,0,0);\n"
"    border-radius: 12px;\n"
"\n"
"    /* use the pixmap as a centered, contained background */\n"
"    background-repeat: no-repeat;\n"
"    background-position: center;\n"
"    background-size: contain;\n"
"\n"
"    /* add a tiny lift on hover */\n"
"    transit"
                        "ion: box-shadow 200ms ease, transform 200ms ease;\n"
"    box-shadow: 0 4px 12px rgba(0,0,0,0.08);\n"
"}\n"
"QLabel#labelDoctorImage:hover {\n"
"    box-shadow: 0 12px 24px rgba(0,0,0,0.16);\n"
"    transform: translateY(-4px);\n"
"}")
        self.verticalLayout = QVBoxLayout(doctorsForm)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(-1, 9, -1, -1)
        self.scrollArea = QScrollArea(doctorsForm)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setMinimumSize(QSize(0, 0))
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scrollAreaWidgetContents_6 = QWidget()
        self.scrollAreaWidgetContents_6.setObjectName(u"scrollAreaWidgetContents_6")
        self.scrollAreaWidgetContents_6.setGeometry(QRect(0, 0, 1256, 1240))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.scrollAreaWidgetContents_6.sizePolicy().hasHeightForWidth())
        self.scrollAreaWidgetContents_6.setSizePolicy(sizePolicy)
        self.scrollAreaWidgetContents_6.setMinimumSize(QSize(0, 0))
        self.scrollAreaWidgetContents_6.setMaximumSize(QSize(16777215, 16777215))
        self.verticalLayout_11 = QVBoxLayout(self.scrollAreaWidgetContents_6)
        self.verticalLayout_11.setSpacing(20)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 20, 0, 20)
        self.frame = QFrame(self.scrollAreaWidgetContents_6)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(750, 1200))
        self.frame.setMaximumSize(QSize(750, 1200))
        self.frame.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.frame.setStyleSheet(u"")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame)
        self.verticalLayout_2.setSpacing(20)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout_27 = QHBoxLayout()
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.labelDoctorDetails = QLabel(self.frame)
        self.labelDoctorDetails.setObjectName(u"labelDoctorDetails")
        self.labelDoctorDetails.setStyleSheet(u"")
        self.labelDoctorDetails.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_27.addWidget(self.labelDoctorDetails)

        self.labelDoctorImage = QLabel(self.frame)
        self.labelDoctorImage.setObjectName(u"labelDoctorImage")
        self.labelDoctorImage.setStyleSheet(u"image: url(:/ui/images/images/doctor.png);")
        self.labelDoctorImage.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_27.addWidget(self.labelDoctorImage)


        self.verticalLayout_2.addLayout(self.horizontalLayout_27)

        self.gridLayout_9 = QGridLayout()
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.gridLayout_9.setVerticalSpacing(15)
        self.lineEditEmail = QLineEdit(self.frame)
        self.lineEditEmail.setObjectName(u"lineEditEmail")
        self.lineEditEmail.setMinimumSize(QSize(0, 0))
        self.lineEditEmail.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditEmail.setStyleSheet(u"")
        self.lineEditEmail.setMaxLength(100)

        self.gridLayout_9.addWidget(self.lineEditEmail, 6, 2, 1, 1)

        self.labelDoctorID = QLabel(self.frame)
        self.labelDoctorID.setObjectName(u"labelDoctorID")
        self.labelDoctorID.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.labelDoctorID, 0, 0, 1, 1)

        self.labelSpecialization = QLabel(self.frame)
        self.labelSpecialization.setObjectName(u"labelSpecialization")
        self.labelSpecialization.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.labelSpecialization, 8, 0, 1, 1)

        self.lineEditFullName = QLineEdit(self.frame)
        self.lineEditFullName.setObjectName(u"lineEditFullName")
        self.lineEditFullName.setMinimumSize(QSize(0, 0))
        self.lineEditFullName.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.lineEditFullName, 2, 2, 1, 1)

        self.lineEditContactNo = QLineEdit(self.frame)
        self.lineEditContactNo.setObjectName(u"lineEditContactNo")
        self.lineEditContactNo.setMinimumSize(QSize(0, 0))
        self.lineEditContactNo.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.lineEditContactNo, 3, 2, 1, 1)

        self.spinBoxExperience = QSpinBox(self.frame)
        self.spinBoxExperience.setObjectName(u"spinBoxExperience")
        self.spinBoxExperience.setMinimumSize(QSize(0, 0))
        self.spinBoxExperience.setMaximumSize(QSize(16777215, 16777215))
        self.spinBoxExperience.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.spinBoxExperience, 9, 2, 1, 1)

        self.comboBoxGender = QComboBox(self.frame)
        self.comboBoxGender.addItem("")
        self.comboBoxGender.addItem("")
        self.comboBoxGender.addItem("")
        self.comboBoxGender.setObjectName(u"comboBoxGender")
        self.comboBoxGender.setMinimumSize(QSize(0, 0))
        self.comboBoxGender.setMaximumSize(QSize(16777215, 16777215))
        self.comboBoxGender.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.comboBoxGender, 7, 2, 1, 1)

        self.comboBoxSpecialization = QComboBox(self.frame)
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.addItem("")
        self.comboBoxSpecialization.setObjectName(u"comboBoxSpecialization")
        self.comboBoxSpecialization.setMinimumSize(QSize(0, 0))
        self.comboBoxSpecialization.setMaximumSize(QSize(16777215, 16777215))
        self.comboBoxSpecialization.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.comboBoxSpecialization, 8, 2, 1, 1)

        self.labelExperience = QLabel(self.frame)
        self.labelExperience.setObjectName(u"labelExperience")
        self.labelExperience.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.labelExperience, 9, 0, 1, 1)

        self.labelEmail = QLabel(self.frame)
        self.labelEmail.setObjectName(u"labelEmail")
        self.labelEmail.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.labelEmail, 6, 0, 1, 1)

        self.labelAddress = QLabel(self.frame)
        self.labelAddress.setObjectName(u"labelAddress")
        self.labelAddress.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.labelAddress, 4, 0, 1, 1)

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

        self.gridLayout_9.addWidget(self.textEditAddress, 4, 2, 1, 1)

        self.labelGender = QLabel(self.frame)
        self.labelGender.setObjectName(u"labelGender")
        self.labelGender.setMinimumSize(QSize(0, 40))
        self.labelGender.setMaximumSize(QSize(16777215, 40))
        self.labelGender.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.labelGender, 7, 0, 1, 1)

        self.labelContactNo = QLabel(self.frame)
        self.labelContactNo.setObjectName(u"labelContactNo")
        self.labelContactNo.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.labelContactNo, 3, 0, 1, 1)

        self.lineEditDoctorID = QLineEdit(self.frame)
        self.lineEditDoctorID.setObjectName(u"lineEditDoctorID")
        self.lineEditDoctorID.setMinimumSize(QSize(0, 0))
        self.lineEditDoctorID.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditDoctorID.setStyleSheet(u"")
        self.lineEditDoctorID.setReadOnly(True)

        self.gridLayout_9.addWidget(self.lineEditDoctorID, 0, 2, 1, 1)

        self.labelFullName = QLabel(self.frame)
        self.labelFullName.setObjectName(u"labelFullName")
        self.labelFullName.setStyleSheet(u"")

        self.gridLayout_9.addWidget(self.labelFullName, 2, 0, 1, 1)


        self.verticalLayout_2.addLayout(self.gridLayout_9)

        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setSpacing(15)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.btnAddDoctor = QPushButton(self.frame)
        self.btnAddDoctor.setObjectName(u"btnAddDoctor")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.btnAddDoctor.sizePolicy().hasHeightForWidth())
        self.btnAddDoctor.setSizePolicy(sizePolicy2)
        self.btnAddDoctor.setStyleSheet(u"")

        self.horizontalLayout_25.addWidget(self.btnAddDoctor)

        self.btnUpdateDoctor = QPushButton(self.frame)
        self.btnUpdateDoctor.setObjectName(u"btnUpdateDoctor")
        sizePolicy2.setHeightForWidth(self.btnUpdateDoctor.sizePolicy().hasHeightForWidth())
        self.btnUpdateDoctor.setSizePolicy(sizePolicy2)
        self.btnUpdateDoctor.setStyleSheet(u"")

        self.horizontalLayout_25.addWidget(self.btnUpdateDoctor)

        self.btnDeleteDoctor = QPushButton(self.frame)
        self.btnDeleteDoctor.setObjectName(u"btnDeleteDoctor")
        sizePolicy2.setHeightForWidth(self.btnDeleteDoctor.sizePolicy().hasHeightForWidth())
        self.btnDeleteDoctor.setSizePolicy(sizePolicy2)
        self.btnDeleteDoctor.setStyleSheet(u"")

        self.horizontalLayout_25.addWidget(self.btnDeleteDoctor)

        self.btnClearDoctor = QPushButton(self.frame)
        self.btnClearDoctor.setObjectName(u"btnClearDoctor")
        sizePolicy2.setHeightForWidth(self.btnClearDoctor.sizePolicy().hasHeightForWidth())
        self.btnClearDoctor.setSizePolicy(sizePolicy2)
        self.btnClearDoctor.setStyleSheet(u"")

        self.horizontalLayout_25.addWidget(self.btnClearDoctor)


        self.verticalLayout_2.addLayout(self.horizontalLayout_25)

        self.horizontalLayout_26 = QHBoxLayout()
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.labelSearchDoctor = QLabel(self.frame)
        self.labelSearchDoctor.setObjectName(u"labelSearchDoctor")
        self.labelSearchDoctor.setStyleSheet(u"")

        self.horizontalLayout_26.addWidget(self.labelSearchDoctor)

        self.lineEditSearchDoctor = QLineEdit(self.frame)
        self.lineEditSearchDoctor.setObjectName(u"lineEditSearchDoctor")
        self.lineEditSearchDoctor.setMinimumSize(QSize(0, 0))
        self.lineEditSearchDoctor.setMaximumSize(QSize(16777215, 16777215))
        self.lineEditSearchDoctor.setStyleSheet(u"")

        self.horizontalLayout_26.addWidget(self.lineEditSearchDoctor)

        self.btnSearchDoctor = QPushButton(self.frame)
        self.btnSearchDoctor.setObjectName(u"btnSearchDoctor")
        sizePolicy2.setHeightForWidth(self.btnSearchDoctor.sizePolicy().hasHeightForWidth())
        self.btnSearchDoctor.setSizePolicy(sizePolicy2)
        self.btnSearchDoctor.setMinimumSize(QSize(92, 0))
        self.btnSearchDoctor.setStyleSheet(u"")

        self.horizontalLayout_26.addWidget(self.btnSearchDoctor)


        self.verticalLayout_2.addLayout(self.horizontalLayout_26)

        self.frameTableWidget = QFrame(self.frame)
        self.frameTableWidget.setObjectName(u"frameTableWidget")
        self.frameTableWidget.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameTableWidget.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frameTableWidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.tableWidgetDoctor = QTableWidget(self.frameTableWidget)
        if (self.tableWidgetDoctor.columnCount() < 8):
            self.tableWidgetDoctor.setColumnCount(8)
        font = QFont()
        font.setBold(True)
        __qtablewidgetitem = QTableWidgetItem()
        __qtablewidgetitem.setFont(font);
        self.tableWidgetDoctor.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        __qtablewidgetitem1.setFont(font);
        self.tableWidgetDoctor.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        __qtablewidgetitem2.setFont(font);
        self.tableWidgetDoctor.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        __qtablewidgetitem3.setFont(font);
        self.tableWidgetDoctor.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        __qtablewidgetitem4.setFont(font);
        self.tableWidgetDoctor.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        __qtablewidgetitem5.setFont(font);
        self.tableWidgetDoctor.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        __qtablewidgetitem6.setFont(font);
        self.tableWidgetDoctor.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        __qtablewidgetitem7.setFont(font);
        self.tableWidgetDoctor.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        self.tableWidgetDoctor.setObjectName(u"tableWidgetDoctor")
        self.tableWidgetDoctor.setStyleSheet(u"background-color: rgb(255, 255, 255);")

        self.verticalLayout_3.addWidget(self.tableWidgetDoctor)


        self.verticalLayout_2.addWidget(self.frameTableWidget)


        self.verticalLayout_11.addWidget(self.frame, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents_6)

        self.verticalLayout.addWidget(self.scrollArea)


        self.retranslateUi(doctorsForm)

        QMetaObject.connectSlotsByName(doctorsForm)
    # setupUi

    def retranslateUi(self, doctorsForm):
        doctorsForm.setWindowTitle(QCoreApplication.translate("doctorsForm", u"HMS - (Doctors Form)", None))
        self.labelDoctorDetails.setText(QCoreApplication.translate("doctorsForm", u"Doctor Details:", None))
        self.labelDoctorImage.setText("")
        self.lineEditEmail.setInputMask("")
        self.lineEditEmail.setText("")
        self.lineEditEmail.setPlaceholderText(QCoreApplication.translate("doctorsForm", u"Enter email address here....", None))
        self.labelDoctorID.setText(QCoreApplication.translate("doctorsForm", u"Doctor-ID", None))
        self.labelSpecialization.setText(QCoreApplication.translate("doctorsForm", u"Specialization:", None))
        self.lineEditFullName.setPlaceholderText(QCoreApplication.translate("doctorsForm", u"Enter your full name", None))
        self.lineEditContactNo.setPlaceholderText(QCoreApplication.translate("doctorsForm", u"eg: 0123-456789", None))
        self.comboBoxGender.setItemText(0, QCoreApplication.translate("doctorsForm", u"Male", None))
        self.comboBoxGender.setItemText(1, QCoreApplication.translate("doctorsForm", u"Female", None))
        self.comboBoxGender.setItemText(2, QCoreApplication.translate("doctorsForm", u"Others", None))

        self.comboBoxSpecialization.setItemText(0, QCoreApplication.translate("doctorsForm", u"Cardiologist", None))
        self.comboBoxSpecialization.setItemText(1, QCoreApplication.translate("doctorsForm", u"Dermatologist", None))
        self.comboBoxSpecialization.setItemText(2, QCoreApplication.translate("doctorsForm", u"Orthopedic", None))
        self.comboBoxSpecialization.setItemText(3, QCoreApplication.translate("doctorsForm", u"Neurologist", None))
        self.comboBoxSpecialization.setItemText(4, QCoreApplication.translate("doctorsForm", u"Pediatrician", None))
        self.comboBoxSpecialization.setItemText(5, QCoreApplication.translate("doctorsForm", u"Opthalmologist", None))
        self.comboBoxSpecialization.setItemText(6, QCoreApplication.translate("doctorsForm", u"Dentist", None))
        self.comboBoxSpecialization.setItemText(7, QCoreApplication.translate("doctorsForm", u"Nephrologist", None))
        self.comboBoxSpecialization.setItemText(8, QCoreApplication.translate("doctorsForm", u"Surgeon", None))
        self.comboBoxSpecialization.setItemText(9, QCoreApplication.translate("doctorsForm", u"Oncologist", None))
        self.comboBoxSpecialization.setItemText(10, QCoreApplication.translate("doctorsForm", u"Psychiatrist", None))
        self.comboBoxSpecialization.setItemText(11, QCoreApplication.translate("doctorsForm", u"Hepatologist", None))
        self.comboBoxSpecialization.setItemText(12, QCoreApplication.translate("doctorsForm", u"Gynaecologist", None))

        self.labelExperience.setText(QCoreApplication.translate("doctorsForm", u"Experience:", None))
        self.labelEmail.setText(QCoreApplication.translate("doctorsForm", u"Email:", None))
        self.labelAddress.setText(QCoreApplication.translate("doctorsForm", u"Address:", None))
        self.textEditAddress.setHtml(QCoreApplication.translate("doctorsForm", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI','sans-serif'; font-size:10pt; font-weight:400; font-style:italic;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Segoe UI'; font-size:9pt; font-style:normal;\"><br /></p></body></html>", None))
        self.textEditAddress.setPlaceholderText(QCoreApplication.translate("doctorsForm", u"eg, House# , Street#  , Near , City , Province , Country etc", None))
        self.labelGender.setText(QCoreApplication.translate("doctorsForm", u"Gender:", None))
        self.labelContactNo.setText(QCoreApplication.translate("doctorsForm", u"Contact No:", None))
        self.labelFullName.setText(QCoreApplication.translate("doctorsForm", u"Full Name:", None))
        self.btnAddDoctor.setText(QCoreApplication.translate("doctorsForm", u"Add", None))
        self.btnUpdateDoctor.setText(QCoreApplication.translate("doctorsForm", u"Update", None))
        self.btnDeleteDoctor.setText(QCoreApplication.translate("doctorsForm", u"Delete", None))
        self.btnClearDoctor.setText(QCoreApplication.translate("doctorsForm", u"Clear", None))
        self.labelSearchDoctor.setText(QCoreApplication.translate("doctorsForm", u"Search Doctor (By Name or ID):", None))
        self.btnSearchDoctor.setText(QCoreApplication.translate("doctorsForm", u"Search", None))
        ___qtablewidgetitem = self.tableWidgetDoctor.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("doctorsForm", u"Doctor ID", None));
        ___qtablewidgetitem1 = self.tableWidgetDoctor.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("doctorsForm", u"Full Name", None));
        ___qtablewidgetitem2 = self.tableWidgetDoctor.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("doctorsForm", u"Contact No", None));
        ___qtablewidgetitem3 = self.tableWidgetDoctor.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("doctorsForm", u"Address", None));
        ___qtablewidgetitem4 = self.tableWidgetDoctor.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("doctorsForm", u"Email", None));
        ___qtablewidgetitem5 = self.tableWidgetDoctor.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("doctorsForm", u"Gender", None));
        ___qtablewidgetitem6 = self.tableWidgetDoctor.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("doctorsForm", u"Specialization", None));
        ___qtablewidgetitem7 = self.tableWidgetDoctor.horizontalHeaderItem(7)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("doctorsForm", u"Experience", None));
    # retranslateUi

