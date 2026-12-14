import sys
from PyQt5 import QtCore, QtWidgets
from PyQt5.QtWidgets import QMainWindow, QWidget, QLabel, QPushButton, QVBoxLayout
from PyQt5.QtCore import QSize
from PyQt5.QtWidgets import QApplication

class HelloWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setMinimumSize(QSize(200, 120))
        self.setWindowTitle("Olá mundo!")

        self.centralWidget = QWidget(self)
        self.setCentralWidget(self.centralWidget)

        # 1. Primeiro criamos os componentes (label e botão)
        self.label = QLabel("Texto inicial", self)
        self.botao = QPushButton("Clique aqui", self)

        # 2. Depois adicionamos ao layout
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.botao)

        self.centralWidget.setLayout(layout)

        # 3. Conectamos o sinal do botão à função
        self.botao.clicked.connect(self.ao_clicar)

    def ao_clicar(self):
        self.label.setText("Você clicou no botão!")

app = QApplication(sys.argv)

janela = HelloWindow()
janela.show()

sys.exit(app.exec_())