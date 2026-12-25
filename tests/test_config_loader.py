import pytest
import json

from config_loader import load_config

def test_load_config_valid():
    data = load_config("config.example.json")
    assert isinstance(data, dict)
    assert "location" in data
    assert "monitoring" in data
    assert "notifications" in data

def test_load_config_missing_file():
    with pytest.raises(FileNotFoundError):
        load_config("brokenfile.json")

def test_load_config_invalid_json():
    with pytest.raises(json.JSONDecodeError):
        load_config("tests/fixtures/invalid_config.json")