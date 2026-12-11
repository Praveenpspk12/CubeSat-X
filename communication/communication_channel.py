import random
import time


class CommunicationChannel:
    """
    Simulates a communication channel between
    a satellite and a ground station.
    """

    def __init__(
        self,
        latency=1.0,
        packet_loss_probability=0.05,
        corruption_probability=0.02
    ):
        self.latency = latency
        self.packet_loss_probability = packet_loss_probability
        self.corruption_probability = corruption_probability

    def transmit(self, packet):
        """Simulate transmission of a telemetry packet."""

        print("Transmitting telemetry packet...")

        time.sleep(self.latency)

        if random.random() < self.packet_loss_probability:
            print("Transmission failed: Packet lost.")
            return None

        transmitted_packet = packet.copy()

        if random.random() < self.corruption_probability:
            transmitted_packet["payload"] += "CORRUPTED"
            print("Warning: Packet corrupted during transmission.")

        print("Transmission completed.")

        return transmitted_packet