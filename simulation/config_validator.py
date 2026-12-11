
import math


class MissionConfigValidator:
    """
    Validates CubeSat-X mission configuration parameters.
    """

    @staticmethod
    def validate(config):

        if not isinstance(config, dict):
            raise ValueError("Mission configuration must be a dictionary.")

        # Required top-level fields
        required_sections = [
            "satellite_id",
            "mission_name",
            "simulation_cycles",
            "communication",
            "battery",
            "temperature"
        ]

        for section in required_sections:
            if section not in config:
                raise ValueError(
                    f"Missing configuration section: {section}"
                )

        # Check section data types
        for section in ["communication", "battery", "temperature"]:
            if not isinstance(config[section], dict):
                raise ValueError(
                    f"Configuration section '{section}' must be a dictionary."
                )

        # Required nested fields
        required_fields = {
            "communication": [
                "latency",
                "packet_loss_probability",
                "corruption_probability"
            ],
            "battery": [
                "initial_percentage",
                "initial_voltage",
                "low_threshold",
                "critical_threshold"
            ],
            "temperature": [
                "initial_celsius",
                "maximum_safe_temperature"
            ]
        }

        for section, fields in required_fields.items():
            for field in fields:
                if field not in config[section]:
                    raise ValueError(
                        f"Missing configuration field: {section}.{field}"
                    )

        # Validate satellite identity
        if (
            not isinstance(config["satellite_id"], str)
            or not config["satellite_id"].strip()
        ):
            raise ValueError("Satellite ID must be a non-empty string.")

        if (
            not isinstance(config["mission_name"], str)
            or not config["mission_name"].strip()
        ):
            raise ValueError("Mission name must be a non-empty string.")

        # Validate simulation cycles
        cycles = config["simulation_cycles"]

        if (
            isinstance(cycles, bool)
            or not isinstance(cycles, int)
            or cycles <= 0
        ):
            raise ValueError(
                "Simulation cycles must be a positive integer."
            )

        communication = config["communication"]
        battery = config["battery"]
        temperature = config["temperature"]

        # Validate communication latency
        latency = communication["latency"]

        if (
            isinstance(latency, bool)
            or not isinstance(latency, (int, float))
            or not math.isfinite(latency)
            or latency < 0
        ):
            raise ValueError("Communication latency must be non-negative.")

        # Validate communication probabilities
        for key in [
            "packet_loss_probability",
            "corruption_probability"
        ]:
            probability = communication[key]

            if (
                isinstance(probability, bool)
                or not isinstance(probability, (int, float))
                or not math.isfinite(probability)
                or not 0 <= probability <= 1
            ):
                raise ValueError(
                    f"{key} must be between 0 and 1."
                )

        # Validate battery percentages and thresholds
        for key in [
            "initial_percentage",
            "low_threshold",
            "critical_threshold"
        ]:
            value = battery[key]

            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
                or not 0 <= value <= 100
            ):
                raise ValueError(
                    f"{key} must be between 0 and 100."
                )

        if not (
            battery["critical_threshold"]
            < battery["low_threshold"]
        ):
            raise ValueError(
                "Critical battery threshold must be lower than low battery threshold."
            )

        # Validate battery voltage
        voltage = battery["initial_voltage"]

        if (
            isinstance(voltage, bool)
            or not isinstance(voltage, (int, float))
            or not math.isfinite(voltage)
            or voltage <= 0
        ):
            raise ValueError("Initial battery voltage must be positive.")

        # Validate temperature settings
        for key in [
            "initial_celsius",
            "maximum_safe_temperature"
        ]:
            value = temperature[key]

            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
            ):
                raise ValueError(
                    f"{key} must be a valid finite number."
                )

        return True
