from PyQt5.QtWidgets import QMessageBox, QPushButton

from input_tab import InputTab


def test_click_empty_shows_warning(monkeypatch):
    warnings = []
    monkeypatch.setattr(QMessageBox, 'warning', lambda *a: warnings.append(a))
    tab = InputTab()
    for button in tab.findChildren(QPushButton):
        if button.text() == 'Баланс продукции':
            button.click()
    assert len(warnings) == 1
