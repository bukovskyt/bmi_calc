# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'bmi.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFormLayout, QLabel, QLineEdit,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 0, 116, 158))
        self.formLayout = QFormLayout(self.widget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.widget)
        self.label.setObjectName(u"label")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label)

        self.lineEdit_height = QLineEdit(self.widget)
        self.lineEdit_height.setObjectName(u"lineEdit_height")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lineEdit_height)

        self.label_2 = QLabel(self.widget)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.lineEdit_weight = QLineEdit(self.widget)
        self.lineEdit_weight.setObjectName(u"lineEdit_weight")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.lineEdit_weight)

        self.pushButton = QPushButton(self.widget)
        self.pushButton.setObjectName(u"pushButton")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.pushButton)

        self.label_result = QLabel(self.widget)
        self.label_result.setObjectName(u"label_result")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_result)

        MainWindow.setCentralWidget(self.centralwidget)
        self.label_2.raise_()
        self.pushButton.raise_()
        self.lineEdit_weight.raise_()
        self.label.raise_()
        self.lineEdit_height.raise_()
        self.label_result.raise_()
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 22))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuEnd = QMenu(self.menubar)
        self.menuEnd.setObjectName(u"menuEnd")
        self.menuHelp = QMenu(self.menubar)
        self.menuHelp.setObjectName(u"menuHelp")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuEnd.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())
        self.menuFile.addSeparator()
        self.menuFile.addSeparator()

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"V\u00fd\u0161ka (m)", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Hmotnost (kg)", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Spo\u010d\u00edtat", None))
        self.label_result.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuEnd.setTitle(QCoreApplication.translate("MainWindow", u"End", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
    # retranslateUi

