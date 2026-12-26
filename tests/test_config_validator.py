import pytest
import config_validator

@pytest.mark.parametrize("value, expected", [
    (-90, True),
    (90, True),
    (100, False),
    (-100, False),
    (0.0, True),
    (34.9, True),
    (-45.5, True),
    ("34.9", False),
    (None, False),
    (90.1, False),
    (-90.1, False),
    ("", False),
    (True, False),
    (False, False)
])

def test_validate_latitude(value, expected):
    lat = config_validator.validate_latitude(value)
    assert lat == expected

@pytest.mark.parametrize("value, expected", [
    (-180, True),
    (180, True),
    (0.0, True),
    (-82.1, True),
    ("82.1", False),
    (None, False),
    (180.1, False),
    (-180.1, False),
    ("", False),
    (True, False),
    (False, False)
])
def test_validate_longitude(value, expected):
    lon = config_validator.validate_longitude(value)
    assert lon == expected
