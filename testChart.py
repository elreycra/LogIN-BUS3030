import sys
import mysql.connector
from mysql.connector import Error

from PySide6.QtWidgets import QApplication, QDialog, QVBoxLayout

import matplotlib
matplotlib.use('QtAgg')
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from frmGraph import Ui_graphDialog


class GraphDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_graphDialog()
        self.ui.setupUi(self)
        self.ui.closeButton.clicked.connect(self.close)

    def setUsername(self, username):
        self.username = username

    def setPassword(self, password):
        self.password = password

    def showGraph(self):
        print('show graph')

        # Lists for chart data
        x_labels = []
        y_counts = []

        # Query: number of platforms per manufacturer
        statementSQL = (
            "SELECT manufacturer, COUNT(*) AS platform_count "
            "FROM platform "
            "GROUP BY manufacturer "
            "ORDER BY manufacturer;"
        )

        print(statementSQL)

        try:
            conn = mysql.connector.connect(
                host='localhost',
                database='hcrobotics',
                user=self.username,
                password=self.password
            )

            if conn.is_connected():
                print('connected to database')
                dbCursor = conn.cursor()
                dbCursor.execute(statementSQL)
                rows = dbCursor.fetchall()

                print(len(rows))

                for tRecords in rows:
                    x_labels.append(str(tRecords[0]))
                    y_counts.append(int(tRecords[1]))

                print('data loaded')
                conn.close()

        except Error as e:
            print(e)

        print('x_labels:', x_labels)
        print('y_counts:', y_counts)

        # Build matplotlib figure
        fig = Figure(figsize=(7, 5))
        canvas = FigureCanvas(fig)
        ax = fig.add_subplot(111)

        x_pos = range(len(x_labels))

        bars = ax.bar(x_pos, y_counts, color='steelblue', width=0.5)

        # X and Y axis labels
        ax.set_xlabel('Manufacturer', fontsize=12)
        ax.set_ylabel('Number of Platforms', fontsize=12)

        # Chart title
        ax.set_title('Platforms by Manufacturer', fontsize=14)

        # Set x tick labels
        ax.set_xticks(list(x_pos))
        ax.set_xticklabels(x_labels, rotation=30, ha='right')

        # Value labels on top of each bar
        for bar, count in zip(bars, y_counts):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.05,
                str(count),
                ha='center', va='bottom', fontsize=10
            )

        ax.grid(axis='y', linestyle='--', alpha=0.6)
        ax.set_ylim(0, max(y_counts) + 1 if y_counts else 5)
        fig.tight_layout()

        # Embed canvas into empty_widget
        layout = QVBoxLayout()
        self.ui.empty_widget.setLayout(layout)
        layout.addWidget(canvas)

        print('graph displayed')


if __name__ == '__main__':
    App = QApplication(sys.argv)
    window = GraphDialog()
    window.setUsername('dbrockway')
    window.setPassword('R3dB@rr0n')
    window.showGraph()
    print('graph finished')
    window.exec()
    sys.exit(App.exec())
