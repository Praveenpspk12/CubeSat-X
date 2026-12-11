import math


class RFLinkBudget:
    """
    Calculates a theoretical RF communication link budget
    between a CubeSat and a ground station.
    """

    def __init__(
        self,
        frequency_mhz=437,
        distance_km=500,
        transmit_power_dbm=30,
        transmit_antenna_gain_dbi=2,
        receive_antenna_gain_dbi=12,
        other_losses_db=2,
        receiver_sensitivity_dbm=-110
    ):

        self.frequency_mhz = frequency_mhz
        self.distance_km = distance_km
        self.transmit_power_dbm = transmit_power_dbm
        self.transmit_antenna_gain_dbi = transmit_antenna_gain_dbi
        self.receive_antenna_gain_dbi = receive_antenna_gain_dbi
        self.other_losses_db = other_losses_db
        self.receiver_sensitivity_dbm = receiver_sensitivity_dbm

        if self.frequency_mhz <= 0 or self.distance_km <= 0:
            raise ValueError("Frequency and distance must be positive.")

    def calculate_free_space_path_loss(self):
        """Calculate free-space path loss in dB."""

        fspl = (
            32.44
            + 20 * math.log10(self.distance_km)
            + 20 * math.log10(self.frequency_mhz)
        )

        return round(fspl, 2)

    def calculate_received_power(self):
        """Estimate signal power received at the ground station."""

        fspl = self.calculate_free_space_path_loss()

        received_power = (
            self.transmit_power_dbm
            + self.transmit_antenna_gain_dbi
            + self.receive_antenna_gain_dbi
            - fspl
            - self.other_losses_db
        )

        return round(received_power, 2)

    def calculate_link_margin(self):
        """Calculate the margin above receiver sensitivity."""

        received_power = self.calculate_received_power()

        return round(
            received_power - self.receiver_sensitivity_dbm,
            2
        )

    def generate_report(self):
        """Display the RF link budget report."""

        fspl = self.calculate_free_space_path_loss()
        received_power = self.calculate_received_power()
        link_margin = self.calculate_link_margin()

        print("\n==========================================")
        print("       CUBESAT-X RF LINK BUDGET")
        print("==========================================")

        print(f"Frequency              : {self.frequency_mhz} MHz")
        print(f"Satellite distance     : {self.distance_km} km")
        print(f"Transmitter power      : {self.transmit_power_dbm} dBm")
        print(f"Transmit antenna gain  : {self.transmit_antenna_gain_dbi} dBi")
        print(f"Receive antenna gain   : {self.receive_antenna_gain_dbi} dBi")
        print(f"Free-space path loss   : {fspl} dB")
        print(f"Other losses           : {self.other_losses_db} dB")
        print(f"Received signal power  : {received_power} dBm")
        print(f"Receiver sensitivity   : {self.receiver_sensitivity_dbm} dBm")
        print(f"Link margin            : {link_margin} dB")

        if link_margin >= 0:
            print("\nLINK STATUS: THEORETICALLY VIABLE")
        else:
            print("\nLINK STATUS: INSUFFICIENT SIGNAL")

        print("==========================================")

        return {
            "fspl_db": fspl,
            "received_power_dbm": received_power,
            "link_margin_db": link_margin,
            "link_status": (
                "THEORETICALLY VIABLE"
                if link_margin >= 0
                else "INSUFFICIENT SIGNAL"
            )
        }


if __name__ == "__main__":

    link = RFLinkBudget()

    link.generate_report()