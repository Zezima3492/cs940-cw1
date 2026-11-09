"""custom exceptions for the tube network."""


# base exceptions
class TubeError(Exception):
    """Base exception for tube network errors."""


class DataStructureError(Exception):
    """Base exception for data structure errors."""


# station exceptions
class InvalidStationError(TubeError):
    """Invalid station information."""


class InvalidCoordinateError(InvalidStationError):
    """Invalid latitude or longitude."""


class DuplicateStationError(TubeError):
    """Station already exists."""


class UnknownStationError(TubeError):
    """Station does not exist."""


# line exceptions
class DuplicateLineError(TubeError):
    """Line already exists."""


class UnknownLineError(TubeError):
    """Line does not exist."""


class LineDoesNotServeStationError(TubeError):
    """Line does not serve the given station."""


# branch exceptions
class DuplicateBranchError(TubeError):
    """Branch already exists."""


class UnknownBranchError(TubeError):
    """Branch does not exist."""


class InvalidBranchError(TubeError):
    """Invalid branch information."""


# prediction and query exceptions
class InvalidPredictionError(TubeError):
    """Invalid prediction information."""


class InvalidQueryError(TubeError):
    """Invalid query parameters."""


# data structure exceptions
class HeapError(DataStructureError):
    """Invalid heap operation."""


class TrieError(DataStructureError):
    """Invalid trie operation."""


class InvalidKeyError(TrieError):
    """Invalid trie key or prefix."""
