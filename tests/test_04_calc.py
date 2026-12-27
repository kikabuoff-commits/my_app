from input_tab import InputTab


def test_calc_shows_result():
    tab = InputTab()
    tab.area.setText('10')
    tab.calc_produced()
    assert tab.produced.text() == '350.00'
