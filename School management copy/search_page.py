from PyQt5 import QtWidgets, QtGui, QtCore
import db

class SearchStudentWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Search Student")
        self.setGeometry(200, 200, 500, 600)
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f8ff;
                font-family: 'Segoe UI';
                font-size: 11pt;
            }
            QLineEdit, QComboBox {
                padding: 8px;
                border-radius: 8px;
                border: 1px solid #aaa;
                background-color: white;
            }
            QPushButton {
                background-color: #0078d7;
                color: white;
                padding: 8px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #005a9e;
            }
        """)

        main_layout = QtWidgets.QVBoxLayout()

        # Title Label
        title_label = QtWidgets.QLabel("Search Student")
        title_label.setFont(QtGui.QFont("Segoe UI", 18, QtGui.QFont.Bold))
        title_label.setAlignment(QtCore.Qt.AlignCenter)
        main_layout.addWidget(title_label)

        # Search controls
        search_layout = QtWidgets.QHBoxLayout()
        self.search_by = QtWidgets.QComboBox()
        self.search_by.addItems(["Id", "RollNo", "Name"])
        self.search_input = QtWidgets.QLineEdit()
        self.search_input.setPlaceholderText("Enter value to search")
        self.search_btn = QtWidgets.QPushButton("Search")
        self.search_btn.clicked.connect(self.search_student)

        search_layout.addWidget(self.search_by)
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_btn)
        main_layout.addLayout(search_layout)

        # Result fields
        self.fields = {}
        labels = ["ID", "Roll No", "Name", "Phone", "Course Name", "Gender", "Tuition Fee", "Email", "Photo Path"]
        for label_text in labels:
            lbl = QtWidgets.QLabel(label_text + ":")
            lbl.setFont(QtGui.QFont("Segoe UI", 10))
            main_layout.addWidget(lbl)
            line_edit = QtWidgets.QLineEdit()
            line_edit.setReadOnly(True)
            main_layout.addWidget(line_edit)
            self.fields[label_text] = line_edit

        self.setLayout(main_layout)

    def search_student(self):
        value = self.search_input.text().strip()
        if not value:
            QtWidgets.QMessageBox.warning(self, "Error", "Please enter a search value")
            return

        row = db.search_student(self.search_by.currentText(), value)

        if row:
            labels = ["ID", "Roll No", "Name", "Phone", "Course Name", "Gender", "Tuition Fee", "Email", "Photo Path"]
            for i, key in enumerate(labels):
                self.fields[key].setText(str(row[i]) if row[i] is not None else "")
        else:
            # Clear fields
            for fld in self.fields.values():
                fld.clear()
            QtWidgets.QMessageBox.information(self, "Not Found", "No matching record found.")

