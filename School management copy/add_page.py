from PyQt5 import QtWidgets, QtGui, QtCore
import db

class AddStudentWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Add Student")
        self.setGeometry(200, 200, 450, 600)
        self.setStyleSheet("""
            QWidget {
                background-color: #e6f2ff;  /* soft blue */
            }
            QLineEdit, QComboBox {
                padding: 6px;
                border-radius: 8px;
                border: 2px solid #a3c2ff;
                font: 11pt 'Segoe UI';
            }
            QLineEdit:focus, QComboBox:focus {
                border: 2px solid #3399ff;
                background-color: #ffffff;
            }
            QPushButton {
                background-color: #3399ff;
                color: white;
                font: bold 12pt 'Segoe UI';
                border-radius: 10px;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #66b3ff;
            }
            QLabel {
                font: bold 12pt 'Segoe UI';
                color: #004080;
            }
        """)

        layout = QtWidgets.QVBoxLayout()
        layout.setSpacing(12)

        # Title
        title = QtWidgets.QLabel("Add Student")
        title.setAlignment(QtCore.Qt.AlignCenter)
        title.setStyleSheet("font: bold 20pt 'Segoe UI'; color: #004080;")
        layout.addWidget(title)

        # Input fields
        self.id_input = QtWidgets.QLineEdit(); self.id_input.setPlaceholderText("ID"); layout.addWidget(self.id_input)
        self.roll_input = QtWidgets.QLineEdit(); self.roll_input.setPlaceholderText("Roll No"); layout.addWidget(self.roll_input)
        self.name_input = QtWidgets.QLineEdit(); self.name_input.setPlaceholderText("Name"); layout.addWidget(self.name_input)
        self.phone_input = QtWidgets.QLineEdit(); self.phone_input.setPlaceholderText("Phone"); layout.addWidget(self.phone_input)
        self.course_input = QtWidgets.QLineEdit(); self.course_input.setPlaceholderText("Course Name"); layout.addWidget(self.course_input)

        self.gender_input = QtWidgets.QComboBox()
        self.gender_input.addItems(["Select Gender", "Male", "Female"])
        layout.addWidget(self.gender_input)

        self.fee_input = QtWidgets.QLineEdit(); self.fee_input.setPlaceholderText("Tuition Fee"); layout.addWidget(self.fee_input)
        self.email_input = QtWidgets.QLineEdit(); self.email_input.setPlaceholderText("Email"); layout.addWidget(self.email_input)

        # Photo path input with browse button
        self.photo_layout = QtWidgets.QHBoxLayout()
        self.photo_input = QtWidgets.QLineEdit()
        self.photo_input.setPlaceholderText("Photo Path")
        self.photo_layout.addWidget(self.photo_input)

        self.photo_btn = QtWidgets.QPushButton("Select Photo")
        self.photo_btn.clicked.connect(self.select_photo)
        self.photo_layout.addWidget(self.photo_btn)

        layout.addLayout(self.photo_layout)

        # Save button
        self.save_btn = QtWidgets.QPushButton("Add Student")
        self.save_btn.clicked.connect(self.save_student)
        layout.addWidget(self.save_btn)

        self.setLayout(layout)

    def select_photo(self):
        file_path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, "Select Photo", "", "Images (*.png *.jpg *.jpeg)"
        )
        if file_path:
            self.photo_input.setText(file_path)  # fill the input with selected path

    def save_student(self):
        photo_path = self.photo_input.text().strip()
        if not photo_path:
            QtWidgets.QMessageBox.warning(self, "Error", "Please enter photo path")
            return

        student_data = {
            "Id": int(self.id_input.text()),
            "RollNo": self.roll_input.text(),
            "Name": self.name_input.text(),
            "Phone": self.phone_input.text(),
            "CourseName": self.course_input.text(),
            "Gender": self.gender_input.currentText(),
            "TuitionFee": float(self.fee_input.text()),
            "Email": self.email_input.text()
        }

        db.add_student(student_data, photo_path)
        QtWidgets.QMessageBox.information(self, "Success", "Student added successfully!")

        # Clear fields
        self.id_input.clear()
        self.roll_input.clear()
        self.name_input.clear()
        self.phone_input.clear()
        self.course_input.clear()
        self.gender_input.setCurrentIndex(0)
        self.fee_input.clear()
        self.email_input.clear()
        self.photo_input.clear()
