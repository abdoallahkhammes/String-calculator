from string_calculator import Add

def test_empty_string_returns_zero():
    assert Add("") == 0

def test_single_number_returns_its_value():
    assert Add("1") == 1

def test_two_numbers_returns_sum():
    assert Add("1,2") == 3
