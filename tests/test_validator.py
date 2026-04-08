from src.validator import validate_well


def test_valid_well():
    assert validate_well("A1")
    assert validate_well("B12")
    assert validate_well("C5")
    assert validate_well("D10")
    assert validate_well("H12")


def test_invalid_well():
    assert not validate_well("Z99")
    assert not validate_well("A13")
    assert not validate_well("1A")
    assert not validate_well("AA1")
    assert not validate_well("")
    assert not validate_well(None)
    assert not validate_well("A0")
    assert not validate_well("H13")
    assert not validate_well("I1")
    assert not validate_well("A-1") 
    assert not validate_well("A1 ")  # Trailing space
    assert not validate_well(" A1")  # Leading space
    assert not validate_well("A1A")  # Extra character  
    assert not validate_well("A")    # Missing number
    assert not validate_well("1")    # Missing letter       
    assert not validate_well("A1.5")  # Decimal in well position    
    assert not validate_well("A1-1")  # Hyphen in well position
    assert not validate_well("A1_1")  # Underscore in well position
    assert not validate_well("A1/1")  # Slash in well position
    assert not validate_well("A1\\1")  # Backslash in well position
    assert not validate_well("A1@1")  # Special character in well position
    assert not validate_well("A1#1")  # Hash in well position
    assert not validate_well("A1$1")  # Dollar sign in well position
    assert not validate_well("A1%1")  # Percent sign in well position
