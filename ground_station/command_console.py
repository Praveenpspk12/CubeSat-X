class CommandConsole:
    """
    Simulates a ground station operator command console.
    """

    def __init__(self, command_handler):
        self.command_handler = command_handler

    def send_command(self, command):

        print(f"\nGROUND STATION COMMAND: {command}")

        response = self.command_handler.process_command(command)

        print("SATELLITE RESPONSE:", response)

        return response