from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QPushButton,
                             QLabel)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from database import session, Record, CULTURES


class ChartTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)
        filters = QHBoxLayout()
        self.f_culture = QComboBox()
        self.f_culture.addItems(['Все'] + CULTURES)
        self.f_year = QComboBox()
        self._reload_years()
        button = QPushButton('Показать диаграмму')
        button.clicked.connect(self.draw)
        for widget in (QLabel('Культура:'), self.f_culture, QLabel('Год:'), self.f_year,
                       button):
            filters.addWidget(widget)
        lay.addLayout(filters)

        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        lay.addWidget(self.canvas)
        self._bars = []
        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)

    def showEvent(self, event):
        self._reload_years()
        super().showEvent(event)

    def _reload_years(self):
        selected = self.f_year.currentText()
        years = sorted({r.year for r in session.query(Record).all()})
        self.f_year.clear()
        self.f_year.addItems(['Все'] + [str(y) for y in years])
        self.f_year.setCurrentIndex(max(self.f_year.findText(selected), 0))

    def draw(self):
        self._reload_years()
        query = session.query(Record)
        if self.f_culture.currentText() != 'Все':
            query = query.filter(Record.culture == self.f_culture.currentText())
        if self.f_year.currentText() != 'Все':
            query = query.filter(Record.year == int(self.f_year.currentText()))
        rows = query.order_by(Record.year, Record.culture, Record.id).all()

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        self._bars = []
        if not rows:
            ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center')
        else:
            series = [
                ('Произведено', [r.produced for r in rows]),
                ('Приобретено', [r.purchased for r in rows]),
                ('Реализация', [r.sold_workers + r.sold_outside for r in rows]),
                ('Семена', [r.seeds for r in rows]),
                ('Остаток на конец', [r.end_balance for r in rows])]
            for i, (name, values) in enumerate(series):
                bars = ax.bar([x + (i - 2) * 0.16 for x in range(len(rows))], values,
                              0.16, label=name)
                for bar, row, value in zip(bars, rows, values):
                    self._bars.append((bar, f'{row.culture} {row.year}: {name} {value:.2f} ц'))
            ax.set_xticks(range(len(rows)))
            ax.set_xticklabels([f'{r.culture}\n{r.year}' for r in rows], fontsize=8)
            ax.set_ylabel('ц')
            ax.axhline(0, color='black', linewidth=0.8)
            ax.legend(fontsize=8)
            self.figure.tight_layout()
        self.canvas.draw()

    def _hit(self, event):
        for bar, text in self._bars:
            if bar.contains(event)[0]:
                return text
        return None

    def on_click(self, event):
        text = self._hit(event)
        if text:
            self.window().setWindowTitle(text)

    def on_move(self, event):
        self.canvas.setCursor(Qt.PointingHandCursor if self._hit(event) else Qt.ArrowCursor)
