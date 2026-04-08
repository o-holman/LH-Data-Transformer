from src.validator import validate_well


def test_valid_well():
    assert validate_well("A1")
    assert validate_well("H12")


def test_invalid_well():
    assert not validate_well("Z99")
    assert not validate_well("A13")