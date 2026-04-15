import sys
import mysql.connector
from mysql.connector import Error

from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QSplashScreen
from PySide6.QtGui import QPixmap, QPainter, QColor, QFont
from PySide6.QtCore import Qt, QTimer, QRect

from frmLogin import Ui_MainWindow
from testDisplayPlatforms import PlatformsWindow


def create_splash_pixmap():
    pixmap = QPixmap(420, 260)
    pixmap.fill(QColor("#4169E1"))

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    # Title
    titleFont = QFont("Arial", 20, QFont.Weight.Bold)
    painter.setFont(titleFont)
    painter.setPen(QColor("#00008B"))
    painter.drawText(QRect(0, 30, 420, 40), Qt.AlignmentFlag.AlignHCenter, "classic models")

    # Divider line
    painter.setPen(QColor("#00008B"))
    painter.drawLine(40, 85, 380, 85)

    # Info rows
    infoFont = QFont("Arial", 11)
    boldFont = QFont("Arial", 11, QFont.Weight.Bold)

    rows = [
        ("Programmer:", "Elias Reyes"),
        ("Date:",       "March 18, 2026"),
        ("Version:",    "Ver. 1.1"),
    ]

    y = 110
    for label, value in rows:
        painter.setFont(boldFont)
        painter.setPen(QColor("#00008B"))
        painter.drawText(QRect(60, y, 130, 24), Qt.AlignmentFlag.AlignLeft, label)
        painter.setFont(infoFont)
        painter.drawText(QRect(200, y, 180, 24), Qt.AlignmentFlag.AlignLeft, value)
        y += 36

    # Footer
    footerFont = QFont("Arial", 9)
    painter.setFont(footerFont)
    painter.setPen(QColor("#1a237e"))
    painter.drawText(QRect(0, 230, 420, 20), Qt.AlignmentFlag.AlignHCenter, "Loading...")

    painter.end()
    return pixmap


class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("LogIN")
        self.ui.btnLogin.clicked.connect(self.login)

    def login(self):
        username = self.ui.txtUsername.text()
        password = self.ui.txtPassword.text()

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user=username,
                password=password,
                database="hcrobotics"
            )

            if conn.is_connected():
                conn.close()
                self.platforms_window = PlatformsWindow(
                    host="localhost",
                    user=username,
                    password=password,
                    database="hcrobotics",
                    parent_window=self
                )
                self.platforms_window.show()
                self.hide()

        except Error as e:
            QMessageBox.critical(self, "Login Failed", f"Connection failed:\n{e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    splash = QSplashScreen(create_splash_pixmap(), Qt.WindowType.WindowStaysOnTopHint)
    splash.show()
    splash.raise_()
    app.processEvents()

    window = LoginWindow()

    QTimer.singleShot(2500, lambda: (splash.close(), window.show()))

    sys.exit(app.exec())
