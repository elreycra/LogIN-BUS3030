
from PySide6.QtCore import (QCoreApplication, QMetaObject, Qt)
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QDialog, QGridLayout, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout
)


class Ui_AboutDialog(object):
    def setupUi(self, AboutDialog):
        if not AboutDialog.objectName():
            AboutDialog.setObjectName("AboutDialog")
        AboutDialog.resize(406, 272)
        AboutDialog.setModal(True)

        # ── Blue background via stylesheet ───────────────────────────────
        AboutDialog.setStyleSheet(
            "QDialog { background-color: #4169E1; }"
            "QLabel  { color: #00008B; }"
            "QPushButton {"
            "  background-color: #1E3A8A;"
            "  color: white;"
            "  border-radius: 4px;"
            "  padding: 4px 16px;"
            "}"
            "QPushButton:hover { background-color: #1e40af; }"
        )

        # ── Outer layout ─────────────────────────────────────────────────
        self.verticalLayout = QVBoxLayout(AboutDialog)
        self.verticalLayout.setContentsMargins(30, 30, 30, 20)
        self.verticalLayout.setSpacing(0)

        # ── Grid for the label / value pairs ─────────────────────────────
        self.gridLayout = QGridLayout()
        self.gridLayout.setHorizontalSpacing(40)
        self.gridLayout.setVerticalSpacing(22)

        fontBold = QFont()
        fontBold.setFamilies(["Arial"])
        fontBold.setPointSize(11)
        fontBold.setBold(True)

        fontValue = QFont()
        fontValue.setFamilies(["Arial"])
        fontValue.setPointSize(11)

        rows = [
            ("Program:",   "classic models"),
            ("Programmer", "Elias Reyes"),
            ("Date:",      "March 18, 2026"),
            ("Version",    "Ver. 1.1"),
        ]

        for row_idx, (key, val) in enumerate(rows):
            lbl_key = QLabel(key, AboutDialog)
            lbl_key.setFont(fontBold)
            lbl_val = QLabel(val, AboutDialog)
            lbl_val.setFont(fontValue)
            self.gridLayout.addWidget(lbl_key, row_idx, 0)
            self.gridLayout.addWidget(lbl_val, row_idx, 1)

        self.verticalLayout.addLayout(self.gridLayout)

        # Spacer pushes Close button to the bottom
        self.verticalLayout.addSpacerItem(
            QSpacerItem(20, 20, QSizePolicy.Policy.Minimum,
                        QSizePolicy.Policy.Expanding)
        )

        # ── Close button — bottom right ───────────────────────────────────
        self.hboxBottom = QHBoxLayout()
        self.hboxBottom.addSpacerItem(
            QSpacerItem(40, 20, QSizePolicy.Policy.Expanding,
                        QSizePolicy.Policy.Minimum)
        )
        self.btnClose = QPushButton("Close", AboutDialog)
        self.btnClose.setObjectName("btnClose")
        self.btnClose.setFixedWidth(80)
        self.hboxBottom.addWidget(self.btnClose)
        self.verticalLayout.addLayout(self.hboxBottom)

        # ── Connections ───────────────────────────────────────────────────
        self.btnClose.clicked.connect(AboutDialog.accept)
        QMetaObject.connectSlotsByName(AboutDialog)

        self.retranslateUi(AboutDialog)

    def retranslateUi(self, AboutDialog):
        AboutDialog.setWindowTitle(
            QCoreApplication.translate("AboutDialog", "About", None))
