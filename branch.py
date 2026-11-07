class Branch:
    def __init__(
        self,
        station_id: str,
        station_name: str,
        interchange_lines: list,
        zones: str,
        lat: float,
        lon: float,
    ):
        self.station_id = station_id
        self.station_name = station_name
        self.interchange_lines = interchange_lines
        self.zones = zones
        self.lat = lat
        self.lon = lon
