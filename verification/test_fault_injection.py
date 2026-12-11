
from communication.communication_channel import CommunicationChannel
from simulation.fault_injector import FaultInjector


def test_communication_failure_injection():
    channel = CommunicationChannel(
        latency=0,
        packet_loss_probability=0.05,
        corruption_probability=0
    )

    injector = FaultInjector(None)

    injector.inject_communication_failure(channel)

    packet = {"payload": "TEST TELEMETRY", "checksum": 12345}
    result = channel.transmit(packet)

    assert result is None
    assert channel.packet_loss_probability == 1.0


def test_communication_recovery(monkeypatch):
    channel = CommunicationChannel(
        latency=0,
        packet_loss_probability=0.12,
        corruption_probability=0
    )

    injector = FaultInjector(None)

    # Inject communication failure
    injector.inject_communication_failure(channel)

    assert channel.packet_loss_probability == 1.0

    # Restore original communication configuration
    injector.reset_communication(channel)

    assert channel.packet_loss_probability == 0.12

    # Make the recovery transmission deterministic.
    monkeypatch.setattr(
        "communication.communication_channel.random.random",
        lambda: 0.5
    )

    # Verify that communication works after recovery
    packet = {"payload": "TEST TELEMETRY", "checksum": 12345}
    result = channel.transmit(packet)

    assert result is not None
