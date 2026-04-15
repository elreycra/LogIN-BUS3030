import sys
import mysql.connector
from mysql.connector import Error
from testDisplayPlatformRecord import PlatformRecordForm

from PySide6.QtGui import QKeySequence
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTableWidgetItem,
    QHeaderView, QMessageBox, QDialog, QTableWidget
)

from frmPlatform import Ui_MainWindow
from frmAbout import Ui_AboutDialog
from testChart import GraphDialog


class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_AboutDialog()
        self.ui.setupUi(self)


class PlatformsWindow(QMainWindow):
    def __init__(self, host, user, password, database, parent_window=None):
        super().__init__()
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.parent_window = parent_window

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Platforms")
        self.menuBar().setNativeMenuBar(False)
        self.ui.tableWidget.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        self.ui.actionExit.setShortcut(QKeySequence("Ctrl+Q"))
        self.ui.actionLogout.setShortcut(QKeySequence("Ctrl+L"))
        self.ui.actionView.setShortcut(QKeySequence("Ctrl+R"))
        self.ui.actionUpdate.setShortcut(QKeySequence("Ctrl+U"))
        self.ui.actionAdd.setShortcut(QKeySequence("Ctrl+N"))
        self.ui.actionDelete.setShortcut(QKeySequence("Ctrl+D"))
        self.ui.actionAbout.setShortcut(QKeySequence("F1"))

        self.ui.actionExit.triggered.connect(self.close)
        self.ui.actionLogout.triggered.connect(self.logout)
        self.ui.actionView.triggered.connect(self.view_record)
        self.ui.actionUpdate.triggered.connect(self.update_record)
        self.ui.actionAdd.triggered.connect(self.add_record)
        self.ui.actionDelete.triggered.connect(self.delete_record)
        self.ui.actionGraph.triggered.connect(self.show_graph)
        self.ui.actionAbout.triggered.connect(self.show_about)
        self.show_table()

    def show_table(self):
        self.ui.tableWidget.clearContents()

        column_headers = ['Platform ID', 'Name', 'Version', 'Manufacturer', 'Website']
        self.ui.tableWidget.setHorizontalHeaderLabels(column_headers)
        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )

            if conn.is_connected():
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM platform")
                rows = cursor.fetchall()

                self.ui.tableWidget.setRowCount(len(rows))

                for row_idx, row_data in enumerate(rows):
                    for col_idx, value in enumerate(row_data):
                        item = QTableWidgetItem(str(value))
                        self.ui.tableWidget.setItem(row_idx, col_idx, item)

                self.statusBar().showMessage(f"{len(rows)} record(s) loaded.", 4000)

        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Could not load data:\n{e}")

        finally:
            try:
                conn.close()
            except Exception:
                pass

    def get_all_ids(self):
        ids = []
        for row in range(self.ui.tableWidget.rowCount()):
            item = self.ui.tableWidget.item(row, 0)
            if item:
                ids.append(item.text())
        return ids

    def view_record(self):
        if self.ui.tableWidget.selectionModel().hasSelection():
            selectedRow = self.ui.tableWidget.currentRow()
            selectedId = self.ui.tableWidget.item(selectedRow, 0).text()
            wRecord = PlatformRecordForm(self)
            wRecord.setUsername(self.user)
            wRecord.setPassword(self.password)
            wRecord.setEditMode('View')
            wRecord.setPlatformID(selectedId)
            wRecord.setAllIDs(self.get_all_ids())
            wRecord.showRecordView()
            wRecord.exec()
        else:
            QMessageBox.warning(self, "No Selection", "Please select a record first.")

    def update_record(self):
        if self.ui.tableWidget.selectionModel().hasSelection():
            selectedRow = self.ui.tableWidget.currentRow()
            selectedId = self.ui.tableWidget.item(selectedRow, 0).text()
            wRecord = PlatformRecordForm(self)
            wRecord.setUsername(self.user)
            wRecord.setPassword(self.password)
            wRecord.setEditMode('Update')
            wRecord.setPlatformID(selectedId)
            wRecord.setAllIDs(self.get_all_ids())
            wRecord.showRecordView()
            wRecord.exec()
            self.show_table()
        else:
            QMessageBox.warning(self, "No Selection", "Please select a record first.")

    def add_record(self):
        wRecord = PlatformRecordForm(self)
        wRecord.setUsername(self.user)
        wRecord.setPassword(self.password)
        wRecord.setEditMode('Add')
        wRecord.showRecordView()
        wRecord.exec()
        self.show_table()

    def delete_record(self):
        if self.ui.tableWidget.selectionModel().hasSelection():
            selectedRow = self.ui.tableWidget.currentRow()
            selectedId = self.ui.tableWidget.item(selectedRow, 0).text()
            wRecord = PlatformRecordForm(self)
            wRecord.setUsername(self.user)
            wRecord.setPassword(self.password)
            wRecord.setEditMode('Delete')
            wRecord.setPlatformID(selectedId)
            wRecord.setAllIDs(self.get_all_ids())
            wRecord.showRecordView()
            wRecord.exec()
            self.show_table()
        else:
            QMessageBox.warning(self, "No Selection", "Please select a record first.")

    def show_graph(self):
        dialog = GraphDialog(self)
        dialog.setUsername(self.user)
        dialog.setPassword(self.password)
        dialog.showGraph()
        dialog.exec()

    def show_about(self):
        dialog = AboutDialog(self)
        dialog.exec()

    def logout(self):
        if self.parent_window:
            self.parent_window.show()
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PlatformsWindow(
        host="localhost",
        user="dbrockway",
        password="R3dB@rr0n",
        database="hcrobotics"
    )
    window.show()
    sys.exit(app.exec())