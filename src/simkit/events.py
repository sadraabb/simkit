class Occasion:
    """Represents a sales event that scales arrival counts and service times."""

    def __init__(self, name, arrival_multiplier=1.0, service_multiplier=1.0):
        """Create an occasion with positive arrival and service multipliers."""
        # Reject non-positive multipliers to avoid invalid simulation scaling
        if arrival_multiplier <= 0:
            raise ValueError("arrival_multiplier must be greater than 0")
        if service_multiplier <= 0:
            raise ValueError("service_multiplier must be greater than 0")

        self.name = name                            # Human-readable occasion name (e.g. "Black Friday")
        self.arrival_multiplier = arrival_multiplier  # Scales how many customers arrive
        self.service_multiplier = service_multiplier  # Scales how long each service takes

    def scale_count(self, count):
        """Scale a base customer count by the arrival multiplier (rounded to an integer)."""
        return round(count * self.arrival_multiplier)

    def scale_service_time(self, service_time):
        """Scale a base service time by the service multiplier."""
        return service_time * self.service_multiplier