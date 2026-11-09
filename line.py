from branch import Branch
from exceptions import DuplicateBranchError, InvalidBranchError, UnknownBranchError


class Line:
    """Represents a Tube line containing multiple branches."""

    def __init__(self, line_id, line_name):
        self.line_id = line_id
        self.line_name = line_name
        self.branches = {}

    def add_branch(self, branch):
        """Add a branch to the line."""

        if not isinstance(branch, Branch):
            raise InvalidBranchError("branch must be a Branch object")

        if branch.branch_id in self.branches:
            raise DuplicateBranchError(
                f"branch {branch.branch_id} already exists on line {self.line_id}"
            )

        self.branches[branch.branch_id] = branch

    def get_branch(self, branch_id):
        """Return a branch using its id."""

        if branch_id not in self.branches:
            raise UnknownBranchError(
                f"branch {branch_id} does not exist on line {self.line_id}"
            )

        return self.branches[branch_id]

    def get_stations(self):
        """Return all unique station ids across the branches."""

        stations = set()

        for branch in self.branches.values():
            for station_id in branch:
                stations.add(station_id)

        return stations

    def __iter__(self):
        return iter(self.get_stations())

    def __len__(self):
        return len(self.get_stations())

    def __contains__(self, station_id):
        return station_id in self.get_stations()

    def __repr__(self):
        stations = sorted(self.get_stations())

        return (
            f"Line(line_id={self.line_id!r}, "
            f"line_name={self.line_name!r}, "
            f"stations={stations})"
        )
