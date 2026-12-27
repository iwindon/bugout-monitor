from config_loader import load_config

def validate_latitude(latitude):
    return validate_coordinate(latitude, -90, 90)

def validate_longitude(longitude):
    return validate_coordinate(longitude, -180, 180)

def validate_coordinate(value, minimum, maximum):
    if isinstance(value, bool):
        return False
    elif isinstance(value, (int, float)) and minimum <= value <= maximum:
        return True
    else:
        return False

def validate_location(location):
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
    if not isinstance(monitoring, dict):
        return False
    if not ("radius_miles" in monitoring and "refresh_minutes" in monitoring and "sources" in monitoring):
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

if __name__ == "__main__":
    config = load_config("config.json")
    lat = config["location"]["latitude"]
    lon = config["location"]["longitude"]
    monitor = config["monitoring"]
    lat_result = validate_latitude(lat)
    lon_result = validate_longitude(lon)
    location = config["location"]
    location_result = validate_location(location)
    monitor_results = validate_monitoring(monitor)
    print(monitor_results)
    print(lat_result, lon_result, location_result)

