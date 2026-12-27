from PyQt5.QtWidgets import QMessageBox

import database
from input_tab import InputTab


def test_save_writes_record(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *a: None)
    tab = InputTab()
    tab.culture.setCurrentText('Ячмень')
    tab.year.setText('2025')
    tab.area.setText('10')
    tab.purchased.setText('100')
    tab.sold_workers.setText('50')
    tab.sold_outside.setText('150')
    tab.seeds.setText('30')
    tab.save()
    record = database.session.query(database.Record).one()
    assert record.culture == 'Ячмень'
    assert record.year == 2025
    assert record.end_balance == 2170
