# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frmPlatformRecord.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(400, 340)
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(80, 70, 71, 16))
        self.label_2 = QLabel(Dialog)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 100, 91, 16))
        self.label_3 = QLabel(Dialog)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(100, 130, 51, 16))
        self.label_4 = QLabel(Dialog)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(70, 160, 81, 16))
        self.label_5 = QLabel(Dialog)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(100, 190, 51, 16))
        self.txtPlatformID = QLineEdit(Dialog)
        self.txtPlatformID.setObjectName(u"txtPlatformID")
        self.txtPlatformID.setGeometry(QRect(170, 70, 113, 21))
        self.txtPlatformName = QLineEdit(Dialog)
        self.txtPlatformName.setObjectName(u"txtPlatformName")
        self.txtPlatformName.setGeometry(QRect(170, 100, 113, 21))
        self.txtPlatformVersion = QLineEdit(Dialog)
        self.txtPlatformVersion.setObjectName(u"txtPlatformVersion")
        self.txtPlatformVersion.setGeometry(QRect(170, 130, 113, 21))
        self.txtPlatformManufacturer = QLineEdit(Dialog)
        self.txtPlatformManufacturer.setObjectName(u"txtPlatformManufacturer")
        self.txtPlatformManufacturer.setGeometry(QRect(170, 160, 113, 21))
        self.txtPlatformWebsite = QLineEdit(Dialog)
        self.txtPlatformWebsite.setObjectName(u"txtPlatformWebsite")
        self.txtPlatformWebsite.setGeometry(QRect(170, 190, 113, 21))
        self.btnSave = QPushButton(Dialog)
        self.btnSave.setObjectName(u"btnSave")
        self.btnSave.setGeometry(QRect(110, 240, 61, 32))
        self.btnCancel = QPushButton(Dialog)
        self.btnCancel.setObjectName(u"btnCancel")
        self.btnCancel.setGeometry(QRect(210, 240, 61, 32))
        self.btnFirst = QPushButton(Dialog)
        self.btnFirst.setObjectName(u"btnFirst")
        self.btnFirst.setGeometry(QRect(20, 285, 70, 28))
        self.btnPrev = QPushButton(Dialog)
        self.btnPrev.setObjectName(u"btnPrev")
        self.btnPrev.setGeometry(QRect(100, 285, 70, 28))
        self.btnNext = QPushButton(Dialog)
        self.btnNext.setObjectName(u"btnNext")
        self.btnNext.setGeometry(QRect(180, 285, 70, 28))
        self.btnLast = QPushButton(Dialog)
        self.btnLast.setObjectName(u"btnLast")
        self.btnLast.setGeometry(QRect(260, 285, 70, 28))

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Platform ID:", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"Platform Name:", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"Version:", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Manufacturer:", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"Website:", None))
        self.btnSave.setText(QCoreApplication.translate("Dialog", u"Save", None))
        self.btnCancel.setText(QCoreApplication.translate("Dialog", u"Cancel", None))
        self.btnFirst.setText(QCoreApplication.translate("Dialog", u"|<< First", None))
        self.btnPrev.setText(QCoreApplication.translate("Dialog", u"< Prev", None))
        self.btnNext.setText(QCoreApplication.translate("Dialog", u"Next >", None))
        self.btnLast.setText(QCoreApplication.translate("Dialog", u"Last >>|", None))
    # retranslateUi

