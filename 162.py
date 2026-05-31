import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel, QLineEdit, 
                             QPushButton, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        MainWindow.setLayoutDirection(Qt.LeftToRight)
        MainWindow.setStyleSheet("background-color: #395248")
        
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        self.label = QLabel(self.centralwidget)
        self.label.setGeometry(130, 50, 531, 31)
        font = QFont()
        font.setFamily("Arial")
        font.setPointSize(18)
        self.label.setFont(font)
        self.label.setStyleSheet("color: white")
        self.label.setText("Перевести из десятичной в двоичную")
        
        self.lineEdit = QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(130, 100, 531, 22)
        font = QFont()
        font.setFamily("Microsoft YaHei UI")
        self.lineEdit.setFont(font)
        self.lineEdit.setStyleSheet("background-color: white")
        
        self.lineEdit_2 = QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(130, 150, 531, 22)
        font = QFont()
        font.setFamily("Microsoft YaHei UI")
        self.lineEdit_2.setFont(font)
        self.lineEdit_2.setStyleSheet("background-color: white")
        
        self.frame = QFrame(self.centralwidget)
        self.frame.setGeometry(0, 270, 801, 331)
        self.frame.setStyleSheet("background-color: #842953")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        
        self.lineEdit_4 = QLineEdit(self.frame)
        self.lineEdit_4.setGeometry(130, 150, 531, 22)
        font = QFont()
        font.setFamily("Microsoft YaHei UI")
        self.lineEdit_4.setFont(font)
        self.lineEdit_4.setStyleSheet("background-color: white")
        
        self.lineEdit_3 = QLineEdit(self.frame)
        self.lineEdit_3.setGeometry(130, 100, 531, 22)
        font = QFont()
        font.setFamily("Microsoft YaHei UI")
        self.lineEdit_3.setFont(font)
        self.lineEdit_3.setStyleSheet("background-color: white")
        
        self.label_2 = QLabel(self.frame)
        self.label_2.setGeometry(130, 50, 531, 31)
        font = QFont()
        font.setFamily("Arial")
        font.setPointSize(18)
        self.label_2.setFont(font)
        self.label_2.setStyleSheet("color: white")
        self.label_2.setText("Перевести из двоичной в десятичную")
        
        self.pushButton_2 = QPushButton(self.frame)
        self.pushButton_2.setGeometry(340, 270, 93, 28)
        self.pushButton_2.setStyleSheet("color:white; background-color: red")
        self.pushButton_2.setText("перевести")
        
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setGeometry(340, 210, 93, 28)
        self.pushButton.setStyleSheet("color:white; background-color: red")
        self.pushButton.setText("перевести")
        
        MainWindow.setCentralWidget(self.centralwidget)

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.pushButton.clicked.connect(self.decimal_to_binary)
        self.pushButton_2.clicked.connect(self.binary_to_decimal)
        self.lineEdit_2.setReadOnly(True)
        self.lineEdit_4.setReadOnly(True)
    
    def decimal_to_binary(self):
        decimal_number = int(self.lineEdit.text())
        binary_result = bin(decimal_number)[2:]
        self.lineEdit_2.setText(binary_result)
    
    def binary_to_decimal(self):
        binary_text = self.lineEdit_3.text()
        decimal_result = int(binary_text, 2)
        self.lineEdit_4.setText(str(decimal_result))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())