
class FaultInjector:
    """
    Simulates abnormal operating conditions
    for CubeSat-X testing.
    """

    def __init__(self, onboard_computer):
        self.obc = onboard_computer
        self.original_packet_loss_probability = None

    def inject_low_battery(self):
        """Simulate a critically low battery."""

        self.obc.sensors.battery_percentage = 10

        print("\nFAULT INJECTED: CRITICALLY LOW BATTERY")

        return self.obc.collect_telemetry()

    def inject_high_temperature(self):
        """Simulate an unusually high internal temperature."""

        self.obc.sensors.temperature = 75

        print("\nFAULT INJECTED: HIGH TEMPERATURE")

        return self.obc.collect_telemetry()

    def inject_communication_failure(self, communication_channel):
        """Simulate complete communication packet loss."""

        if self.original_packet_loss_probability is None:
            self.original_packet_loss_probability = (
                communication_channel.packet_loss_probability
            )

        communication_channel.packet_loss_probability = 1.0

        print("\nFAULT INJECTED: COMMUNICATION FAILURE")

    def reset_communication(self, communication_channel):
        """Restore the original simulated communication setting."""

        if self.original_packet_loss_probability is None:
            print("\nNO COMMUNICATION FAULT TO RESET")
            return

        communication_channel.packet_loss_probability = (
            self.original_packet_loss_probability
        )

        self.original_packet_loss_probability = None

        print("\nCOMMUNICATION CHANNEL RESTORED")
