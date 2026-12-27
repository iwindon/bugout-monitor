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

@pytest.mark.parametrize("value, expected", [
    ({"label": "Home", "latitude": 34.9, "longitude": -82.1}, True),
    ({"latitude": 34.9, "longitude": -82.1}, False),
    ({"label": "Home", "latitude": None, "longitude": -82.1}, False),
    ({"label": "Home", "latitude": 34.9, "longitude": None}, False),
    ({"label": "", "latitude": 34.9, "longitude": 82.1}, False),
    ({"label": "Home", "longitude": -82.1}, False),
    ({"label": "Home", "latitude": 34.9}, False),
    ({"label": None, "latitude": 34.9, "longitude": 82.1}, False),
    ({"label": "   ", "latitude": 34.9, "longitude": 82.1}, False),
    ({"label": 127, "latitude": 34.9, "longitude": 82.1}, False),
    ({"label": "Home", "latitude": 100, "longitude": 82.1}, False),
    ({"label": "Home", "latitude": 34.0, "longitude": 200}, False),
    ({"label": "Home", "latitude": 34.0, "longitude": True}, False),
    ({"label": "Home", "latitude": True, "longitude": 82.1}, False),
    (None, False),
    ([], False)
])

def test_validate_location(value, expected):
    result = config_validator.validate_location(value)
    assert result == expected

@pytest.mark.parametrize("value, expected", [
    ({"radius_miles": 25, "refresh_minutes": 30, "sources": {}}, True),
    ({"radius_miles": 10.5, "refresh_minutes": 30, "sources": {}}, True),
    ({"refresh_minutes": 30, "sources": {}}, False),
    ({"radius_miles": 25, "sources": {}}, False),
    ({"radius_miles": 25, "refresh_minutes": 30}, False),
    ({"radius_miles": 0, "refresh_minutes": 30, "sources": {}}, False),
    ({"radius_miles": -5, "refresh_minutes": 30, "sources": {}}, False),
    ({"radius_miles": "25", "refresh_minutes": 30, "sources": {}}, False),
    ({"radius_miles": True, "refresh_minutes": 30, "sources": {}}, False),
    ({"radius_miles": 25, "refresh_minutes": 0, "sources": {}}, False),
    ({"radius_miles": 25, "refresh_minutes": -5, "sources": {}}, False),
    ({"radius_miles": 25, "refresh_minutes": "25", "sources": {}}, False),
    ({"radius_miles": 25, "refresh_minutes": True, "sources": {}}, False),
    ({"radius_miles": 25, "refresh_minutes": 30, "sources": None}, False),
    ({"radius_miles": 25, "refresh_minutes": 30, "sources": []}, False),
    ({"radius_miles": 25, "refresh_minutes": 2.5, "sources": {}}, False),
    (None, False),
    ([], False)
])
def test_validate_monitoring(value, expected):
    result = config_validator.validate_monitoring(value)
    assert result == expected
