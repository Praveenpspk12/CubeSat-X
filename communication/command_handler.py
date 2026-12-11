
class CommandHandler:
    """
    Processes commands received by the satellite.
    """

    def __init__(self, onboard_computer):
        self.onboard_computer = onboard_computer

    def process_command(self, command):
        """Validate and execute a received command."""

        if not isinstance(command, str):
            return {
                "status": "ERROR",
                "message": "Command must be a string."
            }

        command = command.strip().upper()

        if command == "REQUEST_TELEMETRY":
            return {
                "status": "SUCCESS",
                "message": "Telemetry collected",
                "data": self.onboard_computer.collect_telemetry()
            }

        elif command == "ENTER_SAFE_MODE":
            self.onboard_computer.safe_mode_latched = True
            self.onboard_computer.operating_mode = "SAFE_MODE"

            return {
                "status": "SUCCESS",
                "message": "Satellite entered safe mode"
            }

        elif command == "EXIT_SAFE_MODE":
            return self.onboard_computer.exit_safe_mode()

        else:
            return {
                "status": "ERROR",
                "message": "Unknown command"
            }
