import sys
import mysql.connector
from mysql.connector import Error

from PySide6.QtWidgets import (
    QApplication, QDialog, QMessageBox
)

from frmPlatformRecord import Ui_Dialog


class PlatformRecordForm(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.username = None
        self.password = None
        self.editMode = None
        self.platformID = None
        self.allIDs = []
        self.currentIndex = 0
        self.saved = False

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setWindowTitle("Platform Record")

        self.ui.btnSave.clicked.connect(self.returnrecord)
        self.ui.btnCancel.clicked.connect(self.close)
        self.ui.btnFirst.clicked.connect(self.navigateFirst)
        self.ui.btnPrev.clicked.connect(self.navigatePrev)
        self.ui.btnNext.clicked.connect(self.navigateNext)
        self.ui.btnLast.clicked.connect(self.navigateLast)

    def setUsername(self, username):
        self.username = username

    def setPassword(self, password):
        self.password = password

    def setEditMode(self, mode):
        self.editMode = mode

    def setPlatformID(self, platformID):
        self.platformID = platformID

    def setAllIDs(self, ids):
        self.allIDs = ids
        if platformID := self.platformID:
            if platformID in ids:
                self.currentIndex = ids.index(platformID)

    def showRecordView(self):
        # Hide nav buttons in Add mode (no record to navigate)
        nav_visible = self.editMode != 'Add'
        self.ui.btnFirst.setVisible(nav_visible)
        self.ui.btnPrev.setVisible(nav_visible)
        self.ui.btnNext.setVisible(nav_visible)
        self.ui.btnLast.setVisible(nav_visible)

        if self.editMode == 'View':
            self.ui.btnSave.setVisible(False)
            self.readOnlyOn()
            self.showrecord()

        elif self.editMode == 'Add':
            self.ui.txtPlatformID.setReadOnly(True)
            self.readOnlyOff()
            self.ui.btnSave.setVisible(True)

        elif self.editMode == 'Update':
            self.ui.txtPlatformID.setReadOnly(True)
            self.readOnlyOff()
            self.ui.btnSave.setVisible(True)
            self.showrecord()

        elif self.editMode == 'Delete':
            self.ui.btnSave.setText('Delete')
            self.readOnlyOn()
            self.ui.btnSave.setVisible(True)
            self.showrecord()

        else:
            print('invalid edit mode')

    def readOnlyOn(self):
        self.ui.txtPlatformID.setReadOnly(True)
        self.ui.txtPlatformName.setReadOnly(True)
        self.ui.txtPlatformVersion.setReadOnly(True)
        self.ui.txtPlatformManufacturer.setReadOnly(True)
        self.ui.txtPlatformWebsite.setReadOnly(True)

    def readOnlyOff(self):
        self.ui.txtPlatformName.setReadOnly(False)
        self.ui.txtPlatformVersion.setReadOnly(False)
        self.ui.txtPlatformManufacturer.setReadOnly(False)
        self.ui.txtPlatformWebsite.setReadOnly(False)

    def validateFields(self):
        if not self.ui.txtPlatformName.text().strip():
            QMessageBox.warning(self, "Validation Error", "Platform Name is required.")
            self.ui.txtPlatformName.setFocus()
            return False
        if not self.ui.txtPlatformVersion.text().strip():
            QMessageBox.warning(self, "Validation Error", "Version is required.")
            self.ui.txtPlatformVersion.setFocus()
            return False
        if not self.ui.txtPlatformManufacturer.text().strip():
            QMessageBox.warning(self, "Validation Error", "Manufacturer is required.")
            self.ui.txtPlatformManufacturer.setFocus()
            return False
        if not self.ui.txtPlatformWebsite.text().strip():
            QMessageBox.warning(self, "Validation Error", "Website is required.")
            self.ui.txtPlatformWebsite.setFocus()
            return False
        return True

    def returnrecord(self):
        if self.editMode == 'Add':
            self.createRecord()
        elif self.editMode == 'Update':
            self.updateRecord()
        elif self.editMode == 'Delete':
            self.deleteRecord()

    def closeEvent(self, event):
        if self.editMode in ('Add', 'Update') and not self.saved:
            reply = QMessageBox.question(
                self, "Unsaved Changes",
                "Are you sure you want to exit without saving?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.No:
                event.ignore()
                return
        event.accept()

    def showrecord(self):
        sql = "SELECT * FROM platform WHERE platform_id = %s;"

        try:
            conn = mysql.connector.connect(
                host='localhost',
                database='hcrobotics',
                user=self.username,
                password=self.password
            )

            if conn.is_connected():
                cursor = conn.cursor()
                cursor.execute(sql, (self.platformID,))
                record = cursor.fetchone()

                if record:
                    self.ui.txtPlatformID.setText(str(record[0]))
                    self.ui.txtPlatformName.setText(str(record[1]))
                    self.ui.txtPlatformVersion.setText(str(record[2]))
                    self.ui.txtPlatformManufacturer.setText(str(record[3]))
                    self.ui.txtPlatformWebsite.setText(str(record[4]))

                conn.close()

        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Could not load record:\n{e}")

    def createRecord(self):
        if not self.validateFields():
            return

        platformName = self.ui.txtPlatformName.text().strip()
        platformVersion = self.ui.txtPlatformVersion.text().strip()
        platformManufacturer = self.ui.txtPlatformManufacturer.text().strip()
        platformWebsite = self.ui.txtPlatformWebsite.text().strip()

        sql = "INSERT INTO platform (name, version, manufacturer, website) VALUES (%s, %s, %s, %s);"

        try:
            conn = mysql.connector.connect(
                host='localhost',
                database='hcrobotics',
                user=self.username,
                password=self.password
            )

            if conn.is_connected():
                cursor = conn.cursor()
                cursor.execute(sql, (platformName, platformVersion, platformManufacturer, platformWebsite))
                conn.commit()
                conn.close()
                self.saved = True

        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Could not create record:\n{e}")

        finally:
            if self.saved:
                self.close()

    def updateRecord(self):
        if not self.validateFields():
            return

        reply = QMessageBox.question(
            self, "Confirm Update",
            "Are you sure you want to save changes to this record?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.No:
            return

        platformName = self.ui.txtPlatformName.text().strip()
        platformVersion = self.ui.txtPlatformVersion.text().strip()
        platformManufacturer = self.ui.txtPlatformManufacturer.text().strip()
        platformWebsite = self.ui.txtPlatformWebsite.text().strip()

        sql = "UPDATE platform SET name = %s, version = %s, manufacturer = %s, website = %s WHERE platform_id = %s;"

        try:
            conn = mysql.connector.connect(
                host='localhost',
                database='hcrobotics',
                user=self.username,
                password=self.password
            )

            if conn.is_connected():
                cursor = conn.cursor()
                cursor.execute(sql, (platformName, platformVersion, platformManufacturer, platformWebsite, self.platformID))
                conn.commit()
                conn.close()
                self.saved = True

        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Could not update record:\n{e}")

        finally:
            if self.saved:
                self.close()

    def deleteRecord(self):
        reply = QMessageBox.question(
            self, "Confirm Delete",
            "Are you sure you want to delete this record?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.No:
            return

        sql = "DELETE FROM platform WHERE platform_id = %s;"

        try:
            conn = mysql.connector.connect(
                host='localhost',
                database='hcrobotics',
                user=self.username,
                password=self.password
            )

            if conn.is_connected():
                cursor = conn.cursor()
                cursor.execute(sql, (self.platformID,))
                conn.commit()
                conn.close()
                self.saved = True

        except Error as e:
            if e.errno == 1451:
                QMessageBox.critical(self, "Cannot Delete",
                    "This record cannot be deleted because it is used by another record.")
            else:
                QMessageBox.critical(self, "Database Error", f"Could not delete record:\n{e}")

        finally:
            if self.saved:
                self.close()

    # ── Navigation ────────────────────────────────────────────────────────────

    def navigateFirst(self):
        if self.allIDs:
            self.currentIndex = 0
            self._loadByIndex()

    def navigatePrev(self):
        if self.allIDs and self.currentIndex > 0:
            self.currentIndex -= 1
            self._loadByIndex()

    def navigateNext(self):
        if self.allIDs and self.currentIndex < len(self.allIDs) - 1:
            self.currentIndex += 1
            self._loadByIndex()

    def navigateLast(self):
        if self.allIDs:
            self.currentIndex = len(self.allIDs) - 1
            self._loadByIndex()

    def _loadByIndex(self):
        self.platformID = self.allIDs[self.currentIndex]
        self.showrecord()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    wForm = PlatformRecordForm()
    wForm.setUsername('dbrockway')
    wForm.setPassword('R3dB@rr0n')
    wForm.setEditMode('View')
    wForm.setPlatformID('1')
    wForm.showRecordView()
    wForm.show()
    sys.exit(app.exec())
