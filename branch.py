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

    def add_station(self, station_id: str) -> None:
        """Add a station to the branch."""
        self.stations.append(station_id)

    def station_edges(self):
        """Return a list of edges between stations in the branch."""
        edges = []
        for i in range(len(self.stations) - 1):
            edges.append((self.stations[i], self.stations[i + 1]))
        return edges

    def branch_edges(self):
        """REturn a list of edges between branches in the branch."""
        edges = []
        for next_branch in self.next_branch_ids:
            edges.append((self.branch_id, next_branch))
        return edges

    def __iter__(self):
        """Return an iterator over the stations in the branch."""
        return iter(self.stations)

    def __len__(self):
        """Return the number of stations in the branch."""
        return len(self.stations)

    def __contains__(self, station_id: str) -> bool:
        """Check if a station is in the branch."""
        return any(station_id == station for station in self.stations)

    def __getitem__(self, index: int) -> str:
        """Return the station at the given index."""
        return self.stations[index]

    def __repr__(self):
        return f"Branch (branch_id={self.branch_id}, stations={self.stations}, next_branch_ids={self.next_branch_ids})"
