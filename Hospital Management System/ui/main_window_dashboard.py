# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window_dashboard.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QLayout, QMainWindow, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)
import ui.resource_rc as resource_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1182, 573)
        MainWindow.setMinimumSize(QSize(0, 0))
        MainWindow.setMaximumSize(QSize(16777215, 16777215))
        MainWindow.setStyleSheet(u"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  Global Window Gradient (unchanged)\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QMainWindow, QWidget#centralwidget {\n"
"    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,\n"
"        stop:0 #e0f7fa, stop:1 #80deea);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  Header Banner \u2014 larger & crisper\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelTitleMainDash {\n"
"    font-family: \"Segoe UI\", sans-serif;\n"
"    font-size: 24pt;           /* bumped up */\n"
"    font-weight: 700;          /* heavier */\n"
"    color: #ffffff;\n"
"    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,\n"
"        stop:0 #0288d1, stop:1 #26c6da);\n"
"    padding: 16px;\n"
"    border-radius: 8px;\n"
"    qproperty-alignment: 'AlignCenter"
                        "';\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  Icon Cards \u2014 floating Material cards\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QLabel#labelDoctor,\n"
"QLabel#labelPatient,\n"
"QLabel#labelAppointment,\n"
"QLabel#labelbilling {\n"
"    background-color: white;\n"
"    border-radius: 12px;\n"
"    padding: 24px;\n"
"    qproperty-alignment: 'AlignCenter';\n"
"    /* initial s"
                        "hallow shadow */\n"
"    box-shadow: 0px 4px 8px rgba(0,0,0,0.1);\n"
"    transition: box-shadow 200ms ease, transform 200ms ease;\n"
"}\n"
"\n"
"QLabel#labelDoctor:hover,\n"
"QLabel#labelPatient:hover,\n"
"QLabel#labelAppointment:hover,\n"
"QLabel#labelbilling:hover {\n"
"    /* deepen shadow & slightly lift */\n"
"    box-shadow: 0px 12px 24px rgba(0,0,0,0.2);\n"
"    transform: translateY(-4px) scale(1.03);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  Module Buttons \u2014 crisp, bold & animated\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton {\n"
"	font: 9pt \"Segoe UI Emoji\";\n"
"    font-size: 12pt;           /* slightly larger for clarity */\n"
"    font-weight: 600;\n"
"    color: white;\n"
"    background: qlineargradient(x1:0,y1:0,x2:0,y2:1,\n"
"        stop:0 #0078d7, stop:1 #005fa1);\n"
"    border: none;\n"
"    border-radius: 10px;\n"
"    padding: 12px 22px;\n"
"    min-width: 50px;\n"
"    transition: background 180ms ease, transform 120ms ease;\n"
"    box-shadow: 0px 4px 8px rgba(0,0,0,0.1);\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background: qlineargradient(x1:0,y1:0,x2:0,y2:1,\n"
"        stop:0 #005fa1, stop:1 #004377);\n"
"    transform: translateY(-2px);\n"
"    box-shadow: 0px 10px 20px rgba(0,0,0,0.15);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background: qlineargradient(x1:0,y1:0,x2:0,y2:1,\n"
"        stop:0 #004377, stop:1 #002f5b);\n"
"    tra"
                        "nsform: translateY(0px);\n"
"    box-shadow: 0px 2px 4px rgba(0,0,0,0.2);\n"
"}\n"
"\n"
"/*\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"  Logout Button \u2014 keep blue accent, bump size\n"
"\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500*/\n"
"QPushButton#btnlogout {\n"
"  background-color: #e53935;  /* red */\n"
"  font-weight: bold;\n"
"}\n"
"QPushButton#btnlogout:hover {\n"
"  background-color: #b71c1c;\n"
"}"
                        "\n"
"\n"
"\n"
"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setSpacing(40)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(30, 30, 30, 30)
        self.labelTitleMainDash = QLabel(self.centralwidget)
        self.labelTitleMainDash.setObjectName(u"labelTitleMainDash")
        self.labelTitleMainDash.setMinimumSize(QSize(0, 0))
        self.labelTitleMainDash.setMaximumSize(QSize(16777215, 16777215))
        self.labelTitleMainDash.setStyleSheet(u"")
        self.labelTitleMainDash.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.labelTitleMainDash)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setSpacing(30)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.labelDoctor = QLabel(self.centralwidget)
        self.labelDoctor.setObjectName(u"labelDoctor")
        self.labelDoctor.setMinimumSize(QSize(0, 0))
        self.labelDoctor.setMaximumSize(QSize(16777215, 16777215))
        self.labelDoctor.setStyleSheet(u"image: url(:/ui/images/images/doctor.png);")

        self.horizontalLayout_3.addWidget(self.labelDoctor)

        self.labelPatient = QLabel(self.centralwidget)
        self.labelPatient.setObjectName(u"labelPatient")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelPatient.sizePolicy().hasHeightForWidth())
        self.labelPatient.setSizePolicy(sizePolicy)
        self.labelPatient.setMinimumSize(QSize(0, 0))
        self.labelPatient.setMaximumSize(QSize(16777215, 16777215))
        self.labelPatient.setSizeIncrement(QSize(0, 0))
        self.labelPatient.setStyleSheet(u"image: url(:/ui/images/images/patients.png);")

        self.horizontalLayout_3.addWidget(self.labelPatient)

        self.labelAppointment = QLabel(self.centralwidget)
        self.labelAppointment.setObjectName(u"labelAppointment")
        self.labelAppointment.setMinimumSize(QSize(0, 0))
        self.labelAppointment.setMaximumSize(QSize(16777215, 16777215))
        self.labelAppointment.setStyleSheet(u"image: url(:/ui/images/images/appoint.png);")

        self.horizontalLayout_3.addWidget(self.labelAppointment)

        self.labelbilling = QLabel(self.centralwidget)
        self.labelbilling.setObjectName(u"labelbilling")
        self.labelbilling.setMinimumSize(QSize(0, 0))
        self.labelbilling.setMaximumSize(QSize(16777215, 16777215))
        self.labelbilling.setStyleSheet(u"image: url(:/ui/images/images/billing.png);")

        self.horizontalLayout_3.addWidget(self.labelbilling)


        self.verticalLayout_2.addLayout(self.horizontalLayout_3)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(20)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.btnDoctor = QPushButton(self.centralwidget)
        self.btnDoctor.setObjectName(u"btnDoctor")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.btnDoctor.sizePolicy().hasHeightForWidth())
        self.btnDoctor.setSizePolicy(sizePolicy1)
        self.btnDoctor.setMinimumSize(QSize(94, 0))
        self.btnDoctor.setMaximumSize(QSize(16777215, 16777215))
        self.btnDoctor.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.btnDoctor)

        self.btnPatient = QPushButton(self.centralwidget)
        self.btnPatient.setObjectName(u"btnPatient")
        sizePolicy1.setHeightForWidth(self.btnPatient.sizePolicy().hasHeightForWidth())
        self.btnPatient.setSizePolicy(sizePolicy1)
        self.btnPatient.setMinimumSize(QSize(94, 0))
        self.btnPatient.setMaximumSize(QSize(16777215, 16777215))
        self.btnPatient.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.btnPatient)

        self.btnAppointment = QPushButton(self.centralwidget)
        self.btnAppointment.setObjectName(u"btnAppointment")
        sizePolicy1.setHeightForWidth(self.btnAppointment.sizePolicy().hasHeightForWidth())
        self.btnAppointment.setSizePolicy(sizePolicy1)
        self.btnAppointment.setMinimumSize(QSize(94, 0))
        self.btnAppointment.setMaximumSize(QSize(16777215, 16777215))
        self.btnAppointment.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.btnAppointment)

        self.btnBilling = QPushButton(self.centralwidget)
        self.btnBilling.setObjectName(u"btnBilling")
        sizePolicy1.setHeightForWidth(self.btnBilling.sizePolicy().hasHeightForWidth())
        self.btnBilling.setSizePolicy(sizePolicy1)
        self.btnBilling.setMinimumSize(QSize(94, 0))
        self.btnBilling.setMaximumSize(QSize(16777215, 16777215))
        self.btnBilling.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.btnBilling)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(-1, -1, -1, 100)
        self.btnlogout = QPushButton(self.centralwidget)
        self.btnlogout.setObjectName(u"btnlogout")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.btnlogout.sizePolicy().hasHeightForWidth())
        self.btnlogout.setSizePolicy(sizePolicy2)
        self.btnlogout.setMinimumSize(QSize(94, 0))
        self.btnlogout.setMaximumSize(QSize(16777215, 16777215))
        self.btnlogout.setStyleSheet(u"")

        self.gridLayout.addWidget(self.btnlogout, 0, 0, 1, 1)


        self.verticalLayout_2.addLayout(self.gridLayout)


        self.verticalLayout.addLayout(self.verticalLayout_2)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"HMS - (Dashboard)", None))
        self.labelTitleMainDash.setText(QCoreApplication.translate("MainWindow", u"Welcome to Hospital Management System", None))
        self.labelDoctor.setText("")
        self.labelPatient.setText("")
        self.labelAppointment.setText("")
        self.labelbilling.setText("")
        self.btnDoctor.setText(QCoreApplication.translate("MainWindow", u"Doctors", None))
        self.btnPatient.setText(QCoreApplication.translate("MainWindow", u"Patients", None))
        self.btnAppointment.setText(QCoreApplication.translate("MainWindow", u"Appointments", None))
        self.btnBilling.setText(QCoreApplication.translate("MainWindow", u"Billing", None))
        self.btnlogout.setText(QCoreApplication.translate("MainWindow", u"Logout", None))
    # retranslateUi

