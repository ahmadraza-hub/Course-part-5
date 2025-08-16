from PyQt5 import QtWidgets, QtGui, QtCore
import sys
from add_page import AddStudentWindow
from search_page import SearchStudentWindow


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("School Management System")
        self.setGeometry(300, 150, 700, 400)

        # Bright modern background
        self.setStyleSheet("""
            QMainWindow {
                background-color: qlineargradient(
                    spread:pad, x1:0, y1:0, x2:1, y2:1,
                    stop:0 #ffecd2, stop:1 #fcb69f
                );
            }
        """)

        # Central widget and layout
        central_widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(central_widget)

        # Title label
        title_label = QtWidgets.QLabel("School Management")
        title_label.setFont(QtGui.QFont("Segoe UI", 24, QtGui.QFont.Bold))
        title_label.setAlignment(QtCore.Qt.AlignCenter)
        title_label.setStyleSheet("color: #333333; margin-top: 20px;")

        # Buttons layout (side-by-side)
        button_layout = QtWidgets.QHBoxLayout()

        btn_add = QtWidgets.QPushButton("Add Student")
        btn_search = QtWidgets.QPushButton("Search Student")
       
        for btn in (btn_add, btn_search):
            btn.setFixedSize(180, 60)
            btn.setFont(QtGui.QFont("Segoe UI", 12, QtGui.QFont.Bold))
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #ff7e5f;
                    color: white;
                    border-radius: 10px;
                }
                QPushButton:hover {
                    background-color: #feb47b;
                }
            """)

        # Add buttons to horizontal layout
        button_layout.addStretch()
        button_layout.addWidget(btn_add)
        button_layout.addSpacing(20)
        button_layout.addWidget(btn_search)
        button_layout.addSpacing(20)
        button_layout.addStretch()

        # Add widgets to main vertical layout
        layout.addWidget(title_label)
        layout.addStretch()
        layout.addLayout(button_layout)
        layout.addStretch()

        self.setCentralWidget(central_widget)

        # Connect button actions
        btn_add.clicked.connect(self.open_add_student)
        btn_search.clicked.connect(self.open_search_student)
        

    def open_add_student(self):
        self.add_window = AddStudentWindow()
        self.add_window.show()

    def open_search_student(self):
        self.search_window = SearchStudentWindow()
        self.search_window.show()




if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())












# from PyQt5 import QtWidgets
# from add_page import AddStudentWindow
# from search_page import SearchStudentWindow

# class MainWindow(QtWidgets.QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("School Management System")
#         self.setGeometry(150, 150, 300, 200)

#         layout = QtWidgets.QVBoxLayout()

#         self.add_btn = QtWidgets.QPushButton("Add Student")
#         self.add_btn.clicked.connect(self.open_add_window)
#         layout.addWidget(self.add_btn)

#         self.search_btn = QtWidgets.QPushButton("Search Student")
#         self.search_btn.clicked.connect(self.open_search_window)
#         layout.addWidget(self.search_btn)

#         self.setLayout(layout)

#     def open_add_window(self):
#         self.add_window = AddStudentWindow()
#         self.add_window.show()

#     def open_search_window(self):
#         self.search_window = SearchStudentWindow()
#         self.search_window.show()

# if __name__ == "__main__":
#     app = QtWidgets.QApplication([])
#     window = MainWindow()
#     window.show()
#     app.exec_()






































# # main.py
# import sys
# from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton
# from add_page import AddStudentWindow
# from search_page import SearchStudentWindow

# class MainMenu(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("School Management System")
#         self.setGeometry(300, 200, 400, 200)

#         btn_add = QPushButton("Add Student", self)
#         btn_add.setGeometry(100, 50, 200, 40)
#         btn_add.clicked.connect(self.open_add_student)

#         btn_search = QPushButton("Search Student", self)
#         btn_search.setGeometry(100, 100, 200, 40)
#         btn_search.clicked.connect(self.open_search_student)

#     def open_add_student(self):
#         self.add_window = AddStudentWindow()
#         self.add_window.show()

#     def open_search_student(self):
#         self.search_window = SearchStudentWindow()
#         self.search_window.show()

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     win = MainMenu()
#     win.show()
#     sys.exit(app.exec_())
