"""Station model."""

import math
import re

from exceptions import InvalidCoordinateError, InvalidStationError

TUBE_LINES = {
    "bakerloo",
    "central",
    "circle",
    "district",
    "hammersmith-city",
    "jubilee",
    "metropolitan",
    "northern",
    "piccadilly",
    "victoria",
    "waterloo-city",
}

RADIUS_OF_EARTH = 6371.0


def is_number(value):
    """Check if a value is a valid number."""
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


class Station:
    """Represents a London Underground station."""

    def __init__(self, station_id, station_name, interchange_lines, zones, lat, lon):

        # add validations
        if not isinstance(station_id, str):
            raise InvalidStationError("Invalid station ID")

        if not isinstance(station_name, str):
            raise InvalidStationError("Invalid station name")

        # use regex to validate zone format
        zone_list = re.split(r"[+/]", zones)
        zone_list = [zone.strip() for zone in zone_list]

        if not zone_list or any(not zone for zone in zone_list):
            raise InvalidStationError("Invalid zone format")

        # validate coordinates
        if not is_number(lat) or not -90 <= lat <= 90:
            raise InvalidCoordinateError("Invalid latitude")

        if not is_number(lon) or not -180 <= lon <= 180:
            raise InvalidCoordinateError("Invalid longitude")

        # parse the line records into a list of line ids
        if not isinstance(interchange_lines, list):
            raise InvalidStationError("interchange_lines must be a list")

        line_ids = []

        for record in interchange_lines:
            if not isinstance(record.get("id"), str):
                raise InvalidStationError("Each line record needs a string id")

            line_ids.append(record["id"])

        # initilize attributes
        self.station_id = station_id
        self.station_name = station_name
        self.interchange_lines = line_ids
        self.zones = zone_list
        self.lat = float(lat)
        self.lon = float(lon)

    def is_interchange(self):
        """Check if the station serves more than one Tube line."""

        tube_lines = []

        for line in self.interchange_lines:
            if line in TUBE_LINES:
                tube_lines.append(line)

        return len(tube_lines) > 1

    def distance_to(self, other):
        """Calculate the distance to another station using Haversine formula."""

        if not isinstance(other, Station):
            raise InvalidStationError("distance_to requires a Station")

        lat1 = math.radians(self.lat)
        lat2 = math.radians(other.lat)

        lat_difference = lat2 - lat1
        lon_difference = math.radians(other.lon - self.lon)

        a = (
            math.sin(lat_difference / 2) ** 2
            + math.cos(lat1) * math.cos(lat2) * math.sin(lon_difference / 2) ** 2
        )

        # asin here is the arc sine function, which is the inverse of sine.
        distance = 2 * RADIUS_OF_EARTH * math.asin(min(1.0, math.sqrt(a)))

        return distance

    def __eq__(self, other):
        """Compare stations using their IDs."""

        if not isinstance(other, Station):
            return NotImplemented

        return self.station_id == other.station_id

    def __hash__(self):
        """Generate a hash using the station ID."""

        return hash(self.station_id)

    def __repr__(self):
        return (
            f"Station(station_id={self.station_id!r}, "
            f"station_name={self.station_name!r}, "
            f"zones={self.zones!r}, "
            f"lat={self.lat}, lon={self.lon})"
        )

    def __str__(self):
        return self.station_name
