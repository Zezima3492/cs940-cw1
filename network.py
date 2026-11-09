"""network model for managing lines, stations and predictions."""

import re
import unicodedata

from exceptions import (
    DuplicateLineError,
    DuplicateStationError,
    InvalidQueryError,
    InvalidStationError,
    LineDoesNotServeStationError,
    UnknownLineError,
    UnknownStationError,
)
from heap import Heap
from line import Line
from prediction import Prediction
from station import Station
from trie import Trie

SUFFIX = re.compile(r"\s+underground\s+station$", re.IGNORECASE)
NON_ALNUM = re.compile(r"[^0-9a-z]+")


def normalise(text):
    """Convert text to lowercase and remove accents and punctuation."""

    text = unicodedata.normalize("NFKD", text)

    # remove accent marks
    text = "".join(char for char in text if not unicodedata.combining(char))

    # convert to lowercase and remove apostrophes
    text = text.lower()
    text = text.replace("'", "").replace("\u2019", "")

    # replace other special characters with spaces
    return NON_ALNUM.sub(" ", text).strip()


def check_valid_k(k):
    """Check whether k is a valid query value."""

    if not isinstance(k, int) or isinstance(k, bool):
        raise InvalidQueryError("k must be an integer")

    if k < -1:
        raise InvalidQueryError("k must be -1, 0 or a positive integer")


def train_key(vehicle_id, line_id):
    """Create a unique key for a train."""

    return f"{vehicle_id}{line_id}"


def query_index(index, key, k):
    """Get the k smallest predictions from an index."""

    heap = index.get(key)

    if heap is None:
        return []

    return heap.ksmallest(k)


class Network:
    """Stores lines, stations and train predictions."""

    def __init__(self):
        self.lines = {}
        self.stations = {}

        self.name_trie = Trie()

        # indexes for finding predictions quickly
        self.by_station = {}
        self.by_line = {}
        self.by_station_line = {}
        self.by_train = {}

    # lines and stations

    def add_line(self, line):
        """Add a line to the network."""

        if not isinstance(line, Line):
            raise UnknownLineError("add_line requires a Line")

        if line.line_id in self.lines:
            raise DuplicateLineError(f"line {line.line_id!r} already exists")

        self.lines[line.line_id] = line

    def get_line(self, line_id):
        """Get a line using its ID."""

        try:
            return self.lines[line_id]
        except (KeyError, TypeError):
            raise UnknownLineError(f"unknown line {line_id!r}") from None

    def add_station(self, station):
        """Add a station and index its name."""

        if not isinstance(station, Station):
            raise InvalidStationError("add_station requires a Station")

        existing = self.stations.get(station.station_id)

        if existing is not None:
            if existing.station_name == station.station_name:
                return

            raise DuplicateStationError(
                f"station ID {station.station_id!r} already exists"
            )

        # remove the common underground station suffix
        name = SUFFIX.sub("", station.station_name)

        # add the station name to the trie
        name = normalise(name)
        self.name_trie.insert(name, station)

        self.stations[station.station_id] = station

    def get_station(self, station_id):
        """Get a station using its ID."""

        try:
            return self.stations[station_id]
        except (KeyError, TypeError):
            raise UnknownStationError(f"unknown station {station_id!r}") from None

    # predictions

    def add_prediction(self, prediction):
        """Add a prediction to all relevant indexes."""

        if not isinstance(prediction, Prediction):
            raise InvalidQueryError("add_prediction requires a Prediction")

        # sort predictions by arrival time and then vehicle ID
        key = (prediction.time_to_station, prediction.vehicle_id)

        station_id = prediction.naptan_id
        line_id = prediction.line_id

        # add the prediction to each index
        indexes = [
            (self.by_station, station_id),
            (self.by_line, line_id),
            (self.by_station_line, (station_id, line_id)),
            (self.by_train, train_key(prediction.vehicle_id, line_id)),
        ]

        for index, index_key in indexes:
            if index_key not in index:
                index[index_key] = Heap()

            index[index_key].push(key, prediction)

    def search_by_prefix(self, prefix):
        """Find stations whose name contains a word starting with the prefix."""

        if not isinstance(prefix, str):
            raise InvalidQueryError("prefix must be a string")

        prefix = normalise(prefix)

        matches = self.name_trie.search_by_prefix(prefix)

        return sorted(
            matches, key=lambda station: (station.station_name, station.station_id)
        )

    def next_arrivals_by_station(self, station_id, k):
        """Get the next k arrivals at a station."""

        check_valid_k(k)

        if station_id not in self.stations and station_id not in self.by_station:
            raise UnknownStationError(f"unknown station {station_id!r}")

        return query_index(self.by_station, station_id, k)

    def next_arrivals_by_line(self, line_id, k):
        """Get the next k arrivals on a line."""

        check_valid_k(k)

        if line_id not in self.lines and line_id not in self.by_line:
            raise UnknownLineError(f"unknown line {line_id!r}")

        return query_index(self.by_line, line_id, k)

    def next_arrivals_by_station_and_line(self, station_id, line_id, k):
        """Get the next k arrivals for a station on a particular line."""

        check_valid_k(k)

        self.get_station(station_id)
        line = self.get_line(line_id)

        if station_id not in line:
            raise LineDoesNotServeStationError(
                f"line {line_id!r} does not serve station {station_id!r}"
            )

        key = (station_id, line_id)

        return query_index(self.by_station_line, key, k)

    def next_stations_by_train(self, vehicle_id, line_id, k):
        """Get the next k station predictions for a train."""

        check_valid_k(k)

        key = train_key(vehicle_id, line_id)

        return query_index(self.by_train, key, k)

    def __repr__(self):
        """return a readable representation of the network."""

        return f"Network(lines={len(self.lines)}, stations={len(self.stations)})"
