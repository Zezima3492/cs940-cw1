"""Arrival prediction model."""

from exceptions import InvalidPredictionError


class Prediction:
    """Represents the expected arrival of a train at a station."""

    def __init__(
        self,
        vehicle_id,
        naptan_id,
        line_id,
        platform_name,
        destination_id,
        time_to_station,
        current_location,
    ):

        # validate arrival time
        if not isinstance(time_to_station, int) or isinstance(time_to_station, bool):
            raise InvalidPredictionError("time_to_station must be an integer")

        if time_to_station < 0:
            raise InvalidPredictionError("time_to_station cannot be negative")

        # store prediction information
        self.vehicle_id = vehicle_id
        self.naptan_id = naptan_id
        self.line_id = line_id
        self.platform_name = platform_name
        self.destination_id = destination_id
        self.time_to_station = time_to_station
        self.current_location = current_location

    def __lt__(self, other):
        """Compare predictions by arrival time and vehicle ID."""

        if not isinstance(other, Prediction):
            return NotImplemented

        if self.time_to_station != other.time_to_station:
            return self.time_to_station < other.time_to_station

        return self.vehicle_id < other.vehicle_id

    def __repr__(self):
        """Return a readable representation of the prediction."""

        return (
            f"Prediction(vehicle_id={self.vehicle_id!r}, "
            f"naptan_id={self.naptan_id!r}, "
            f"line_id={self.line_id!r}, "
            f"platform_name={self.platform_name!r}, "
            f"destination_id={self.destination_id!r}, "
            f"time_to_station={self.time_to_station}, "
            f"current_location={self.current_location!r})"
        )
