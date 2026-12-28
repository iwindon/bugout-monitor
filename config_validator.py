"""Configuration validation functions for SITREP."""
# pylint: disable=too-many-return-statements
from config_loader import load_config

def validate_latitude(latitude):
    """Return True if latitude is a valid geographic coordinate."""
    return validate_coordinate(latitude, -90, 90)

def validate_longitude(longitude):
    """Return True if longitude is a valid geographic coordinate."""
    return validate_coordinate(longitude, -180, 180)

def validate_coordinate(value, minimum, maximum):
    """Return True if latitude and longitude is a valid geographic coordinate."""
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)) and minimum <= value <= maximum:
        return True
    return False

def validate_location(location):
    """Return True if location is valid."""
    if not isinstance(location, dict):
        return False
    if not ("label" in location and "longitude" in location and "latitude" in location):
        return False
    if not isinstance(location["label"], str):
        return False
    if not location["label"].strip():
        return False
    if not validate_longitude(location["longitude"]):
        return False
    if not validate_latitude(location["latitude"]):
        return False
    return True

def validate_monitoring(monitoring):
    """Return True if monitoring is valid."""
    if not isinstance(monitoring, dict):
        return False
    if not ("radius_miles" in monitoring and "refresh_minutes"
             in monitoring and "sources" in monitoring):
        return  False
    if isinstance(monitoring["radius_miles"], bool):
        return False
    if isinstance(monitoring["refresh_minutes"], bool):
        return False
    if not isinstance(monitoring["radius_miles"], (int, float)):
        return False
    if not isinstance(monitoring["refresh_minutes"], int):
        return False
    if monitoring["radius_miles"] <= 0:
        return False
    if monitoring["refresh_minutes"] <= 0:
        return False
    if not isinstance(monitoring["sources"], dict):
        return False
    return True

def validate_notifications(notifications):
    """Return True if notifications is valid."""
    if not isinstance(notifications, dict):
        return False
    if not "enabled" in notifications:
        return False
    if not isinstance(notifications["enabled"], bool):
        return False
    return True

def validate_config(config):
    """Return True if full configuration is valid."""
    if not isinstance(config, dict):
        return False
    if not ("location" in config and "monitoring" in config and "notifications" in config):
        return False
    if not validate_location(config["location"]):
        return False
    if not validate_monitoring(config["monitoring"]):
        return False
    if not validate_notifications(config["notifications"]):
        return False
    return True

if __name__ == "__main__":
    loaded_config = load_config("config.json")
    validation = validate_config(loaded_config)
    print(validation)
