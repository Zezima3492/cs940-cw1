import math

from exceptions import CoordinateError


class Station:
    def __init__(
        self,
        station_id: str,
        station_name: str,
        interchange_lines: list,
        zones: str,
        lat: float,
        lon: float,
    ):

        if lat < -90 or lat > 90:
            raise CoordinateError(
                f"Latitude {lat} is out of bounds. Must be between -90 and 90."
            )

        if lon < -180 or lon > 180:
            raise CoordinateError(
                f"Longitude {lon} is out of bounds. Must be between -180 and 180."
            )

        self.station_id = station_id
        self.station_name = station_name
        self.interchange_lines = interchange_lines
        self.zones = zones
        self.lat = lat
        self.lon = lon

    def is_interchange(self) -> bool:
        """Check if the station is an interchange station."""
        return len(self.interchange_lines) > 1

    def distance_to(self, station) -> float:
        """Calculate the distance to another station."""
        # Using the haversine formula for distance calculation
        R = 6371  # radius of the Earth in kilometers
        lat1, lon1 = math.radians(self.lat), math.radians(self.lon)
        lat2, lon2 = math.radians(station.lat), math.radians(station.lon)

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = (
            math.sin(dlat / 2) ** 2
            + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
        )
        # math.atan2 returns the arc tangent of y/x in radians.
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return R * c

    def __eq__(self, other):
        if not isinstance(other, Station):
            return NotImplemented
        return self.station_id == other.station_id

    def __hash__(self):
        return hash(self.station_id)

    def __repr__(self):
        return f"Station({self.station_id}, {self.station_name})"

    def __str__(self):
        return f"Station({self.station_id}, {self.station_name})"
