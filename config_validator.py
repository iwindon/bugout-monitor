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


if __name__ == "__main__":
    config = load_config("config.json")
    lat = config["location"]["latitude"]
    lon = config["location"]["longitude"]
    lat_result = validate_latitude(lat)
    lon_result = validate_longitude(lon)
    print(lat_result, lon_result)
