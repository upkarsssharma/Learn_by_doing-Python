from bill_helpers import calc_discount, is_valid_pin

def test_discount_normal():
    assert calc_discount(1000, 15) == 850.0

def test_discount_zero():
    assert calc_discount(500, 0) == 500.0

def test_pin_rules():
    assert is_valid_pin("110001") is True
    assert is_valid_pin("01234") is False
