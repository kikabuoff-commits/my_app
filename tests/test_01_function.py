from input_tab import InputTab


def test_balance_function():
    tab = InputTab()
    tab.area.setText('10')
    tab.purchased.setText('100')
    tab.sold_workers.setText('50')
    tab.sold_outside.setText('150')
    tab.seeds.setText('30')
    assert tab._balance()['end_balance'] == 2220
