
import json
import zlib


class TelemetryPacket:
    """
    Creates and validates simulated satellite telemetry packets.
    """

    def __init__(self, telemetry_data):
        self.telemetry_data = telemetry_data

    def create_packet(self):
        """Convert telemetry data into a JSON packet."""

        packet_data = json.dumps(
            self.telemetry_data,
            sort_keys=True
        )

        checksum = zlib.crc32(packet_data.encode("utf-8"))

        return {
            "payload": packet_data,
            "checksum": checksum
        }

    @staticmethod
    def validate_packet(packet):
        """Check whether the packet data matches its checksum."""

        payload = packet["payload"]
        received_checksum = packet["checksum"]

        calculated_checksum = zlib.crc32(
            payload.encode("utf-8")
        )

        return calculated_checksum == received_checksum
