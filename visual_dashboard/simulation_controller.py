
import json
from pathlib import Path

from simulation.satellite_simulator import SatelliteSimulator
from communication.telemetry import TelemetryPacket
from simulation.fault_injector import FaultInjector
from simulation.rf_link_budget import RFLinkBudget


class SimulationController:
    """
    Connects the CubeSat-X simulation engine to the Streamlit dashboard.

    All readings and communication activity are software simulations.
    """

    def __init__(self):
        self.project_root = Path(__file__).resolve().parent.parent

        self.simulator = SatelliteSimulator(
            config_path=str(
                self.project_root / "data" / "mission_config.json"
            )
        )

        self.fault_injector = FaultInjector(self.simulator.obc)

        self.telemetry_history = []
        self.communication_history = []

        self.cycle_count = 0
        self.successful_packets = 0
        self.failed_packets = 0
        self.last_result = None

        self.rf_link = RFLinkBudget()

    def run_cycle(self):
        """Execute one complete simulated telemetry cycle."""

        self.cycle_count += 1

        telemetry = self.simulator.obc.collect_telemetry()

        packet = TelemetryPacket(telemetry).create_packet()

        received_packet = self.simulator.communication.transmit(packet)

        received_data = self.simulator.ground_station.receive_telemetry(
            received_packet
        )

        if received_data is None:
            self.failed_packets += 1

            result = {
                "cycle": self.cycle_count,
                "status": "FAILED",
                "telemetry": telemetry,
                "checksum": packet["checksum"],
                "message": "Telemetry packet was not received or validated."
            }

            self.simulator.logger.log_event(
                "WARNING",
                f"Telemetry reception failed during dashboard cycle "
                f"{self.cycle_count}"
            )

        else:
            decoded_telemetry = json.loads(received_data)

            self.successful_packets += 1
            self.telemetry_history.append(decoded_telemetry)

            result = {
                "cycle": self.cycle_count,
                "status": "SUCCESS",
                "telemetry": decoded_telemetry,
                "checksum": packet["checksum"],
                "message": "Telemetry received and CRC32 validated."
            }

            self.simulator.logger.log_event(
                "TELEMETRY",
                f"Telemetry successfully received during dashboard cycle "
                f"{self.cycle_count}"
            )

        self.communication_history.append({
            "cycle": self.cycle_count,
            "status": result["status"]
        })

        self.last_result = result

        return result

    def execute_command(self, command):
        """Execute a command using the existing command handler."""

        result = self.simulator.command_handler.process_command(command)

        self.simulator.logger.log_event(
            "COMMAND",
            f"{command}: {result.get('message', result.get('status'))}"
        )

        return result

    def inject_low_battery(self):
        """Inject a simulated critical battery condition."""

        telemetry = self.fault_injector.inject_low_battery()

        self.simulator.logger.log_event(
            "FAULT",
            "Critical battery fault injected"
        )

        return telemetry

    def inject_high_temperature(self):
        """Inject a simulated high-temperature condition."""

        telemetry = self.fault_injector.inject_high_temperature()

        self.simulator.logger.log_event(
            "FAULT",
            "High temperature fault injected"
        )

        return telemetry

    def inject_communication_failure(self):
        """Force simulated packet loss to 100 percent."""

        self.fault_injector.inject_communication_failure(
            self.simulator.communication
        )

        self.simulator.logger.log_event(
            "FAULT",
            "Communication failure injected"
        )

    def reset_communication(self):
        """Restore the original simulated packet-loss setting."""

        self.fault_injector.reset_communication(
            self.simulator.communication
        )

        self.simulator.logger.log_event(
            "RECOVERY",
            "Communication settings restored"
        )

    def get_rf_report(self):
        """Return calculated theoretical RF link-budget values."""

        return {
            "frequency_mhz": self.rf_link.frequency_mhz,
            "distance_km": self.rf_link.distance_km,
            "free_space_path_loss": (
                self.rf_link.calculate_free_space_path_loss()
            ),
            "received_power": (
                self.rf_link.calculate_received_power()
            ),
            "link_margin": (
                self.rf_link.calculate_link_margin()
            )
        }

    def get_mission_events(self):
        """Return recorded mission events."""

        return self.simulator.logger.read_events()

    def reset_mission(self):
        """Create a fresh simulation and clear dashboard history."""

        self.__init__()
