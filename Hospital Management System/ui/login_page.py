# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login_page.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)
import ui.resource_rc as resource_rc

class Ui_login_form(object):
    def setupUi(self, login_form):
        if not login_form.objectName():
            login_form.setObjectName(u"login_form")
        login_form.resize(649, 586)
        login_form.setStyleSheet(u"QDialog {\n"
"  background: qlineargradient(x1:0,y1:0,x2:0,y2:1,\n"
"      stop:0 #e3f2fd, stop:1 #bbdefb);\n"
"}\n"
"\n"
"QWidget#formContainer {\n"
"  background-color: white;\n"
"  border-radius: 12px;\n"
"}\n"
"\n"
"QLabel#labelTitle {\n"
"    font-family: \"Segoe UI\", Arial, sans-serif;\n"
"    font-size: 24pt;\n"
"    font-weight: 800;\n"
"    color: #2E2E2E;           /* charcoal */\n"
"    qproperty-alignment: 'AlignCenter';\n"
"    margin-bottom: 20px;\n"
"}\n"
"\n"
"QLabel#labelTitleLogin {\n"
"    font-family: \"Segoe UI\", Arial, sans-serif;\n"
"    font-size: 20pt;\n"
"    font-weight: 700;\n"
"    color: #0078D7;           /* accent blue */\n"
"    qproperty-alignment: 'AlignCenter';\n"
"    margin-bottom: 24px;\n"
"}\n"
"\n"
"\n"
"QLabel#labelUsername,\n"
"QLabel#labelPassword {\n"
"	font: 10pt \"Segoe UI Emoji\";\n"
"    color: #555555;           /* medium gray */\n"
"    qproperty-alignment: 'AlignRight | AlignVCenter';\n"
"    padding-right: 10px;\n"
"}\n"
"\n"
"\n"
"QLineEdit {\n"
"    font"
                        "-family: \"Segoe UI\", Arial, sans-serif;\n"
"    font-size: 10pt;\n"
"    color: #2E2E2E;\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #CCCCCC;\n"
"    border-radius: 5px;\n"
"    padding: 6px 8px;\n"
"    min-height: 24px;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid #0078D7;  /* accent on focus */\n"
"    background-color: #FAFCFF;\n"
"}\n"
"\n"
"QPushButton#btnlogin {\n"
"  font: 11pt \"Segoe UI\";\n"
"  font-weight: bold;\n"
"  color: #fff;\n"
"  border: none;\n"
"  border-radius: 6px;\n"
"  padding: 10px 20px;\n"
"  background: qlineargradient(x1:0,y1:0,x2:1,y2:0,\n"
"      stop:0 #1976d2, stop:1 #42a5f5);\n"
"  transition: background 200ms ease-in-out;\n"
"  margin-top: 16px;\n"
"}\n"
"\n"
"QPushButton#btnlogin:hover {\n"
"  background: qlineargradient(x1:0,y1:0,x2:1,y2:0,\n"
"      stop:0 #1565c0, stop:1 #1e88e5);\n"
"}\n"
"\n"
"QPushButton#btnlogin:pressed {\n"
"  background: qlineargradient(x1:0,y1:0,x2:1,y2:0,\n"
"      stop:0 #0d47a1, stop:1 #1565c0);\n"
"}\n"
"")
        self.verticalLayout_2 = QVBoxLayout(login_form)
        self.verticalLayout_2.setSpacing(16)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(20, 20, 20, 0)
        self.verticalSpacer_2 = QSpacerItem(448, 11, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_2)

        self.formContainer = QWidget(login_form)
        self.formContainer.setObjectName(u"formContainer")
        self.formContainer.setStyleSheet(u"background-color: white;\n"
"border-radius: 8px;\n"
"")
        self.verticalLayout = QVBoxLayout(self.formContainer)
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(60, 20, 60, 60)
        self.labelTitle = QLabel(self.formContainer)
        self.labelTitle.setObjectName(u"labelTitle")
        self.labelTitle.setStyleSheet(u"")
        self.labelTitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.labelTitle.setWordWrap(False)

        self.verticalLayout.addWidget(self.labelTitle)

        self.labelTitleLogin = QLabel(self.formContainer)
        self.labelTitleLogin.setObjectName(u"labelTitleLogin")
        self.labelTitleLogin.setMinimumSize(QSize(151, 71))
        self.labelTitleLogin.setStyleSheet(u"")
        self.labelTitleLogin.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.labelTitleLogin)

        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setHorizontalSpacing(16)
        self.formLayout_2.setContentsMargins(40, 20, 40, 20)
        self.labelUsername = QLabel(self.formContainer)
        self.labelUsername.setObjectName(u"labelUsername")
        self.labelUsername.setStyleSheet(u"")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelUsername)

        self.lineEditUsername = QLineEdit(self.formContainer)
        self.lineEditUsername.setObjectName(u"lineEditUsername")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineEditUsername)

        self.labelPassword = QLabel(self.formContainer)
        self.labelPassword.setObjectName(u"labelPassword")
        self.labelPassword.setStyleSheet(u"")

        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.LabelRole, self.labelPassword)

        self.lineEditPassword = QLineEdit(self.formContainer)
        self.lineEditPassword.setObjectName(u"lineEditPassword")

        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.FieldRole, self.lineEditPassword)


        self.verticalLayout.addLayout(self.formLayout_2)


        self.verticalLayout_2.addWidget(self.formContainer, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer = QSpacerItem(118, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.btnlogin = QPushButton(login_form)
        self.btnlogin.setObjectName(u"btnlogin")
        self.btnlogin.setMinimumSize(QSize(100, 0))
        self.btnlogin.setMaximumSize(QSize(100, 16777215))
        self.btnlogin.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btnlogin.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.btnlogin)

        self.horizontalSpacer_2 = QSpacerItem(148, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.verticalSpacer = QSpacerItem(111, 66, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)


        self.retranslateUi(login_form)

        QMetaObject.connectSlotsByName(login_form)
    # setupUi

    def retranslateUi(self, login_form):
        login_form.setWindowTitle(QCoreApplication.translate("login_form", u"HMS - (Login)", None))
        self.labelTitle.setText(QCoreApplication.translate("login_form", u"Hospital Management System", None))
        self.labelTitleLogin.setText(QCoreApplication.translate("login_form", u"Login Page", None))
        self.labelUsername.setText(QCoreApplication.translate("login_form", u"Username:", None))
        self.labelPassword.setText(QCoreApplication.translate("login_form", u"Password:", None))
        self.btnlogin.setText(QCoreApplication.translate("login_form", u"Log in", None))
    # retranslateUi

