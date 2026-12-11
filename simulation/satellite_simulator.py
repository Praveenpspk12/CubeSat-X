
import json

from satellite.onboard_computer import OnboardComputer
from communication.telemetry import TelemetryPacket
from communication.communication_channel import CommunicationChannel
from communication.command_handler import CommandHandler
from ground_station.ground_station import GroundStation
from ground_station.dashboard import TelemetryDashboard
from ground_station.command_console import CommandConsole
from simulation.mission_scenario import MissionLogger
from simulation.config_validator import MissionConfigValidator


class SatelliteSimulator:
    """
    Integrates the CubeSat-X satellite and ground station.
    """

    def __init__(self, config_path="data/mission_config.json"):

        # Load mission configuration
        with open(config_path, "r", encoding="utf-8") as file:
            self.config = json.load(file)

        # Validate mission configuration before initialization
        MissionConfigValidator.validate(self.config)

        # Read subsystem configuration
        temperature_config = self.config["temperature"]
        battery_config = self.config["battery"]
        communication_config = self.config["communication"]

        # Initialize satellite onboard computer
        self.obc = OnboardComputer(
            satellite_id=self.config["satellite_id"],
            initial_temperature=temperature_config["initial_celsius"],
            initial_battery_voltage=battery_config["initial_voltage"],
            initial_battery_percentage=battery_config["initial_percentage"],
            low_battery_threshold=battery_config["low_threshold"],
            critical_battery_threshold=battery_config["critical_threshold"],
            maximum_safe_temperature=temperature_config[
                "maximum_safe_temperature"
            ]
        )

        # Initialize mission event logger
        self.logger = MissionLogger()

        # Initialize simulated communication channel
        self.communication = CommunicationChannel(
            latency=communication_config["latency"],
            packet_loss_probability=communication_config[
                "packet_loss_probability"
            ],
            corruption_probability=communication_config[
                "corruption_probability"
            ]
        )

        # Initialize ground station components
        self.ground_station = GroundStation()
        self.dashboard = TelemetryDashboard()

        # Initialize command handling system
        self.command_handler = CommandHandler(self.obc)
        self.command_console = CommandConsole(self.command_handler)

    def run_mission(self):

        cycles = self.config["simulation_cycles"]

        print("\n==========================================")
        print("       CUBESAT-X MISSION SIMULATION")
        print("==========================================")
        print("Satellite:", self.config["satellite_id"])
        print("Mission:", self.config["mission_name"])
        print("Simulation cycles:", cycles)

        # Record mission startup
        self.logger.log_event(
            "SYSTEM",
            "CubeSat-X mission simulation started"
        )

        for cycle in range(1, cycles + 1):

            print(f"\n\n========== MISSION CYCLE {cycle} ==========")

            # Collect satellite telemetry
            telemetry = self.obc.collect_telemetry()

            # Create telemetry packet
            packet = TelemetryPacket(telemetry).create_packet()

            # Transmit telemetry packet
            received_packet = self.communication.transmit(packet)

            # Ground station receives and validates packet
            received_data = self.ground_station.receive_telemetry(
                received_packet
            )

            # Record communication failure
            if received_data is None:
                self.logger.log_event(
                    "WARNING",
                    f"Telemetry reception failed during cycle {cycle}"
                )

            # Record successful telemetry reception
            else:
                self.logger.log_event(
                    "TELEMETRY",
                    f"Telemetry successfully received during cycle {cycle}"
                )

                # Display received telemetry
                self.dashboard.display(
                    json.loads(received_data)
                )

        # Record mission completion
        print("\n==========================================")
        print("       MISSION SIMULATION COMPLETED")
        print("==========================================")

        self.logger.log_event(
            "SYSTEM",
            "CubeSat-X mission simulation completed"
        )
