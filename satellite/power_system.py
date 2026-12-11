
class PowerSystem:
    """
    Simulates the Electrical Power System (EPS)
    of a CubeSat.
    """

    def __init__(
        self,
        low_battery_threshold=30.0,
        critical_battery_threshold=15.0
    ):
        self.safe_mode = False
        self.power_status = "NORMAL"

        self.low_battery_threshold = low_battery_threshold
        self.critical_battery_threshold = critical_battery_threshold

        if not 0 <= critical_battery_threshold < low_battery_threshold <= 100:
            raise ValueError(
                "Battery thresholds must satisfy: "
                "0 <= critical < low <= 100"
            )

    def check_battery(self, battery_percentage):
        """Evaluate battery condition."""

        if not 0 <= battery_percentage <= 100:
            raise ValueError("Battery percentage must be between 0 and 100.")

        if battery_percentage <= self.critical_battery_threshold:
            self.power_status = "CRITICAL"
            self.safe_mode = True

        elif battery_percentage <= self.low_battery_threshold:
            self.power_status = "LOW"

        else:
            self.power_status = "NORMAL"
            self.safe_mode = False

        return {
            "battery_percentage": battery_percentage,
            "power_status": self.power_status,
            "safe_mode": self.safe_mode
        }

    def get_power_status(self):
        """Return current power-system status."""

        return {
            "power_status": self.power_status,
            "safe_mode": self.safe_mode
        }
