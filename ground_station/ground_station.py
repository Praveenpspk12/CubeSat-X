from communication.telemetry import TelemetryPacket


class GroundStation:
    """
    Simulates a ground station receiving satellite telemetry.
    """

    def receive_telemetry(self, packet):
        """Receive and validate a telemetry packet."""

        if packet is None:
            print("GROUND STATION: No packet received.")
            return None

        if not TelemetryPacket.validate_packet(packet):
            print("GROUND STATION: Invalid telemetry packet!")
            return None

        print("GROUND STATION: Telemetry received successfully.")

        return packet["payload"]