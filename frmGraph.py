from PySide6.QtCore import (QCoreApplication, QMetaObject)
from PySide6.QtWidgets import (
    QDialog, QPushButton, QSizePolicy, QWidget,
    QVBoxLayout, QHBoxLayout, QSpacerItem
)


class Ui_graphDialog(object):
    def setupUi(self, graphDialog):
        if not graphDialog.objectName():
            graphDialog.setObjectName("graphDialog")
        graphDialog.resize(800, 600)

        # Outer vertical layout
        self.verticalLayout = QVBoxLayout(graphDialog)
        self.verticalLayout.setContentsMargins(10, 10, 10, 10)
        self.verticalLayout.setSpacing(8)

        # Empty widget — chart will be embedded here
        self.empty_widget = QWidget(graphDialog)
        self.empty_widget.setObjectName("empty_widget")
        self.empty_widget.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )
        self.verticalLayout.addWidget(self.empty_widget)

        # Bottom row — Close button centered
        self.hboxBottom = QHBoxLayout()
        self.hboxBottom.addSpacerItem(
            QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        )
        self.closeButton = QPushButton("Close", graphDialog)
        self.closeButton.setObjectName("closeButton")
        self.closeButton.setFixedWidth(80)
        self.hboxBottom.addWidget(self.closeButton)
        self.hboxBottom.addSpacerItem(
            QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        )
        self.verticalLayout.addLayout(self.hboxBottom)

        self.retranslateUi(graphDialog)
        QMetaObject.connectSlotsByName(graphDialog)

    def retranslateUi(self, graphDialog):
        graphDialog.setWindowTitle(
            QCoreApplication.translate("graphDialog", "Platform Report", None)
        )
