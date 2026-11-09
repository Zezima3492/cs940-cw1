"""Branch model."""

from exceptions import InvalidBranchError


class Branch:
    """Represents a branch of a line containing stations in travel order."""

    def __init__(self, branch_id, next_branch_ids=None):

        # validate branch ID
        if not isinstance(branch_id, int):
            raise InvalidBranchError("Invalid branch ID")

        # set next branches
        if next_branch_ids is None:
            next_branch_ids = []

        for branch in next_branch_ids:
            if not isinstance(branch, int):
                raise InvalidBranchError("Next branch IDs must be integers")

        # initilize attributes
        self.branch_id = branch_id
        self.next_branch_ids = list(next_branch_ids)
        self.stations = []

    def add_station(self, station):
        """Add a station to the end of the branch."""

        if not isinstance(station, str) or not station:
            raise InvalidBranchError("Invalid station ID")

        self.stations.append(station)

    def station_edges(self):
        """Return edges between consecutive stations."""

        edges = []

        for i in range(len(self.stations) - 1):
            edges.append((self.stations[i], self.stations[i + 1]))

        return edges

    def branch_edges(self):
        """Return edges connecting this branch to its next branches."""

        edges = []

        for branch in self.next_branch_ids:
            edges.append((self.branch_id, branch))

        return edges

    def __iter__(self):
        """Allow iteration over stations."""
        return iter(self.stations)

    def __len__(self):
        """Return the number of stations."""
        return len(self.stations)

    def __contains__(self, station):
        """Check if a station belongs to this branch."""
        return station in self.stations

    def __getitem__(self, index):
        """Get a station using its index."""
        return self.stations[index]

    def __repr__(self):
        """Return a readable representation of the branch."""
        return (
            f"Branch(branch_id={self.branch_id}, "
            f"next_branch_ids={self.next_branch_ids}, "
            f"stations={self.stations})"
        )
