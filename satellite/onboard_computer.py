
from satellite.sensors import SatelliteSensors
from satellite.power_system import PowerSystem


class OnboardComputer:
    """
    Simulates the main onboard computer of a CubeSat.
    """

    def __init__(
        self,
        satellite_id="SAT-001",
        initial_temperature=25.0,
        initial_battery_voltage=8.2,
        initial_battery_percentage=100.0,
        low_battery_threshold=30.0,
        critical_battery_threshold=15.0,
        maximum_safe_temperature=60.0
    ):
        self.sensors = SatelliteSensors(
            initial_temperature=initial_temperature,
            initial_battery_voltage=initial_battery_voltage,
            initial_battery_percentage=initial_battery_percentage
        )

        self.power_system = PowerSystem(
            low_battery_threshold=low_battery_threshold,
            critical_battery_threshold=critical_battery_threshold
        )

        self.satellite_id = satellite_id
        self.maximum_safe_temperature = maximum_safe_temperature

        self.operating_mode = "NORMAL"
        self.safe_mode_latched = False

    def collect_telemetry(self):
        """Collect sensor data and evaluate satellite health."""

        readings = self.sensors.get_all_readings()

        power_status = self.power_system.check_battery(
            readings["battery_percentage"]
        )

        # Latch safe mode when a critical condition occurs.
        if (
            power_status["safe_mode"]
            or readings["temperature"] >= self.maximum_safe_temperature
        ):
            self.safe_mode_latched = True

        self.operating_mode = (
            "SAFE_MODE" if self.safe_mode_latched else "NORMAL"
        )

        telemetry = {
            "satellite_id": self.satellite_id,
            "temperature": readings["temperature"],
            "battery_voltage": readings["battery_voltage"],
            "battery_percentage": readings["battery_percentage"],
            "power_status": power_status["power_status"],
            "operating_mode": self.operating_mode
        }

        return telemetry

    def exit_safe_mode(self):
        """
        Allow safe-mode recovery only when all safety
        conditions are healthy.
        """

        battery_percentage = self.sensors.battery_percentage
        temperature = self.sensors.temperature

        # Reject recovery if the power system reports a critical fault.
        if self.power_system.safe_mode:
            return {
                "status": "REJECTED",
                "message": "Cannot exit: critical battery condition."
            }

        if battery_percentage <= self.power_system.low_battery_threshold:
            return {
                "status": "REJECTED",
                "message": "Cannot exit: battery level is not healthy."
            }

        if temperature >= self.maximum_safe_temperature:
            return {
                "status": "REJECTED",
                "message": "Cannot exit: temperature is above the safe limit."
            }

        # Confirm battery condition before clearing the safe-mode latch.
        self.power_system.check_battery(battery_percentage)

        self.safe_mode_latched = False
        self.operating_mode = "NORMAL"

        return {
            "status": "SUCCESS",
            "message": "Satellite safely returned to normal mode."
        }
