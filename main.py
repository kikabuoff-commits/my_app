import sys

# ПОДСКАЗКА: добавили QLabel в импорт из QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget, QLabel
# ПОДСКАЗКА: добавили Qt для выравнивания текста по центру
from PyQt5.QtCore import Qt

from chart_tab import ChartTab
from input_tab import InputTab


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Баланс продукции растениеводства')
        self.resize(900, 700)
        tabs = QTabWidget()
        tabs.addTab(InputTab(), 'Ввод данных')
        tabs.addTab(ChartTab(), 'Диаграмма')
        self.setCentralWidget(tabs)

        # ПОДСКАЗКА: создаём метку с ФИО разработчика
        self.name_label = QLabel("Разработчик: Новиков М.А.")
        # ПОДСКАЗКА: выравниваем по центру
        self.name_label.setAlignment(Qt.AlignCenter)
        # ПОДСКАЗКА: добавляем в статус-бар (внизу окна справа)
        self.statusBar().addPermanentWidget(self.name_label)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())