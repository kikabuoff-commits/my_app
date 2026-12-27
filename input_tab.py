import math

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QFormLayout, QHBoxLayout, QComboBox,
                             QLineEdit, QPushButton, QMessageBox, QTableWidget,
                             QTableWidgetItem, QHeaderView)

from database import session, Record, CULTURES, YIELD, START_BALANCE

ROWS = ['Остаток на начало', 'Произведено', 'Приобретено', 'Реализация', 'Семена',
        'Остаток на конец']


class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)
        form = QFormLayout()
        lay.addLayout(form)

        self.culture = QComboBox()
        self.culture.addItems(CULTURES)
        self.year = QLineEdit()
        self.yield_ = QLineEdit()
        self.area = QLineEdit()
        self.purchased = QLineEdit()
        self.sold_workers = QLineEdit()
        self.sold_outside = QLineEdit()
        self.seeds = QLineEdit()
        self.produced = QLineEdit()
        self.sold_total = QLineEdit()
        self.end_balance = QLineEdit()
        for field in (self.yield_, self.produced, self.sold_total, self.end_balance):
            field.setReadOnly(True)

        for label, widget in [
                ('Культура:', self.culture), ('Год:', self.year),
                ('Урожайность, ц/га:', self.yield_), ('Площадь посева, га:', self.area),
                ('Приобретено, ц:', self.purchased),
                ('Реализация работникам, ц:', self.sold_workers),
                ('Реализация сторонним, ц:', self.sold_outside), ('Семена, ц:', self.seeds),
                ('Объём производства, ц:', self.produced),
                ('Общий объём реализации, ц:', self.sold_total),
                ('Остаток на конец, ц:', self.end_balance)]:
            form.addRow(label, widget)

        buttons = QHBoxLayout()
        lay.addLayout(buttons)
        for text, slot in [('Объём производства', self.calc_produced),
                           ('Общий объём реализации', self.calc_sold),
                           ('Баланс продукции', self.calc_balance),
                           ('Сохранить в БД', self.save)]:
            button = QPushButton(text)
            button.clicked.connect(slot)
            buttons.addWidget(button)

        self.table = QTableWidget(len(ROWS), 1)
        self.table.setHorizontalHeaderLabels(['Количество, ц'])
        self.table.setVerticalHeaderLabels(ROWS)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setMinimumHeight(220)
        lay.addWidget(self.table)

        self.culture.currentTextChanged.connect(self._set_yield)
        for field in (self.area, self.purchased, self.sold_workers, self.sold_outside,
                      self.seeds):
            field.textChanged.connect(self._reset_results)
        self._set_yield()

    def _set_yield(self):
        self.yield_.setText(str(YIELD[self.culture.currentText()]))
        self._reset_results()

    def _reset_results(self):
        for field in (self.produced, self.sold_total, self.end_balance):
            field.clear()
        self.table.clearContents()

    def _numbers(self, *fields):
        try:
            values = [float(f.text().replace(',', '.')) for f in fields]
        except ValueError:
            values = []
        if not values or any(v < 0 or not math.isfinite(v) for v in values):
            QMessageBox.warning(self, 'Ошибка', 'Заполните поля неотрицательными числами')
            return None
        return values

    def _balance(self):
        values = self._numbers(self.area, self.purchased, self.sold_workers,
                               self.sold_outside, self.seeds)
        if values is None:
            return None
        area, purchased, workers, outside, seeds = values
        yield_ = YIELD[self.culture.currentText()]
        produced = area * yield_
        end = START_BALANCE + produced + purchased - (workers + outside) - seeds
        return dict(area=area, yield_=yield_, produced=produced, purchased=purchased,
                    sold_workers=workers, sold_outside=outside, seeds=seeds,
                    end_balance=end)

    def calc_produced(self):
        values = self._numbers(self.area)
        if values:
            self.produced.setText(f'{values[0] * YIELD[self.culture.currentText()]:.2f}')

    def calc_sold(self):
        values = self._numbers(self.sold_workers, self.sold_outside)
        if values:
            self.sold_total.setText(f'{sum(values):.2f}')

    def calc_balance(self):
        data = self._balance()
        if data is None:
            return
        column = [START_BALANCE, data['produced'], data['purchased'],
                  data['sold_workers'] + data['sold_outside'], data['seeds'],
                  data['end_balance']]
        for row, value in enumerate(column):
            self.table.setItem(row, 0, QTableWidgetItem(f'{value:.2f}'))
        self.end_balance.setText(f"{data['end_balance']:.2f}")

    def save(self):
        year = self.year.text().strip()
        if not year.isdecimal():
            QMessageBox.warning(self, 'Ошибка', 'Укажите год числом')
            return
        data = self._balance()
        if data is None:
            return
        session.add(Record(culture=self.culture.currentText(), year=int(year), **data))
        session.commit()
        QMessageBox.information(self, 'Готово', 'Запись сохранена')
