
import random


class SatelliteSensors:
    """
    Simulates basic onboard sensors of a CubeSat.
    Sensor starting values are loaded through configuration.
    """

    def __init__(
        self,
        initial_temperature=25.0,
        initial_battery_voltage=8.2,
        initial_battery_percentage=100.0
    ):
        self.temperature = initial_temperature
        self.battery_voltage = initial_battery_voltage
        self.battery_percentage = initial_battery_percentage

    def read_temperature(self):
        """Simulate internal satellite temperature."""
        self.temperature += random.uniform(-0.3, 0.3)
        return round(self.temperature, 2)

    def read_battery_voltage(self):
        """Simulate battery voltage."""
        self.battery_voltage -= random.uniform(0.001, 0.01)
        self.battery_voltage = max(self.battery_voltage, 6.0)
        return round(self.battery_voltage, 2)

    def read_battery_percentage(self):
        """Simulate remaining battery charge."""
        self.battery_percentage -= random.uniform(0.01, 0.1)
        self.battery_percentage = max(self.battery_percentage, 0.0)
        return round(self.battery_percentage, 2)

    def get_all_readings(self):
        """Collect all sensor readings."""
        return {
            "temperature": self.read_temperature(),
            "battery_voltage": self.read_battery_voltage(),
            "battery_percentage": self.read_battery_percentage()
        }
