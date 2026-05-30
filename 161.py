from PyQt5 import QtCore, QtGui, QtWidgets
import sys

try:
    from currency_converter import CurrencyConverter
    converter_available = True
except:
    converter_available = False
    print("Установите currency_converter: pip install currency_converter")

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setStyleSheet("background-color: #23232e")
        
        self.groupBox = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox.setGeometry(QtCore.QRect(-1, 330, 801, 270))
        self.groupBox.setStyleSheet("background-color: #fb5b5f")
        self.groupBox.setObjectName("groupBox")
        
        self.input_cur = QtWidgets.QLineEdit(self.groupBox)
        self.input_cur.setGeometry(QtCore.QRect(40, 60, 711, 31))
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        font.setPointSize(10)
        self.input_cur.setFont(font)
        self.input_cur.setStyleSheet("background-color:#22222e; border:2px solid#f66867; border-radius:30; color:white;")
        
        self.input_sum = QtWidgets.QLineEdit(self.groupBox)
        self.input_sum.setGeometry(QtCore.QRect(40, 100, 711, 31))
        self.input_sum.setFont(font)
        self.input_sum.setStyleSheet("background-color:#22222e; border:2px solid#f66867; border-radius:30; color:white;")
        
        self.output_cur = QtWidgets.QLineEdit(self.groupBox)
        self.output_cur.setGeometry(QtCore.QRect(40, 140, 711, 31))
        self.output_cur.setFont(font)
        self.output_cur.setStyleSheet("background-color:#22222e; border:2px solid#f66867; border-radius:30; color:white;")
        
        self.output_sum = QtWidgets.QLineEdit(self.groupBox)
        self.output_sum.setGeometry(QtCore.QRect(40, 190, 711, 31))
        self.output_sum.setFont(font)
        self.output_sum.setStyleSheet("background-color:#22222e; border:2px solid#f66867; border-radius:30; color:white;")
        
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(270, 60, 261, 41))
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        font.setPointSize(22)
        self.label.setFont(font)
        self.label.setStyleSheet("color: white")
        self.label.setText("КОНВЕРТЕР")
        
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(560, 210, 201, 91))
        self.pushButton.setStyleSheet("QPushButton{background-color: #fb5b5d;border-radius: 30;color: white;} QPushButton: pressed {background-color: #fa4244;}")
        self.pushButton.setText("Конвертировать")
        
        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
    
    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle("Конвертер валют")
        self.groupBox.setTitle("Конвертер")

class CurrencyConv(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.input_cur.setPlaceholderText('Из валюты (USD, EUR, RUB)')
        self.ui.input_sum.setPlaceholderText('Сколько')
        self.ui.output_cur.setPlaceholderText('В валюту (USD, EUR, RUB)')
        self.ui.output_sum.setPlaceholderText('Итого')
        self.ui.output_sum.setReadOnly(True)
        self.ui.pushButton.clicked.connect(self.converter)
    
    def converter(self):
        if not converter_available:
            self.ui.output_sum.setText("Установите currency_converter")
            return
        try:
            c = CurrencyConverter()
            input_cur = self.ui.input_cur.text().upper().strip()
            output_cur = self.ui.output_cur.text().upper().strip()
            input_sum = float(self.ui.input_sum.text())
            output_sum = round(c.convert(input_sum, input_cur, output_cur), 2)
            self.ui.output_sum.setText(str(output_sum))
        except Exception as e:
            self.ui.output_sum.setText("Ошибка!")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = CurrencyConv()
    window.show()
    sys.exit(app.exec_())