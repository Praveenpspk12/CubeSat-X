from communication.telemetry import TelemetryPacket
from communication.communication_channel import CommunicationChannel


def test_valid_telemetry_packet():

    data = {
        "satellite_id": "SAT-001",
        "temperature": 25.0
    }

    packet = TelemetryPacket(data).create_packet()

    assert TelemetryPacket.validate_packet(packet) is True


def test_corrupted_telemetry_packet():

    data = {
        "satellite_id": "SAT-001",
        "temperature": 25.0
    }

    packet = TelemetryPacket(data).create_packet()

    packet["payload"] += "CORRUPTED"

    assert TelemetryPacket.validate_packet(packet) is False


def test_packet_loss():

    channel = CommunicationChannel(
        latency=0,
        packet_loss_probability=1.0,
        corruption_probability=0
    )

    packet = {
        "payload": "TEST",
        "checksum": 12345
    }

    result = channel.transmit(packet)

    assert result is None