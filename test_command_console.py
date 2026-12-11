
from satellite.onboard_computer import OnboardComputer
from communication.command_handler import CommandHandler
from ground_station.command_console import CommandConsole


def test_console_sends_telemetry_command(capsys):
    obc = OnboardComputer()
    handler = CommandHandler(obc)
    console = CommandConsole(handler)

    response = console.send_command("REQUEST_TELEMETRY")

    output = capsys.readouterr().out

    assert response["status"] == "SUCCESS"
    assert "GROUND STATION COMMAND" in output
    assert "REQUEST_TELEMETRY" in output
    assert "SATELLITE RESPONSE" in output
    assert response["data"]["satellite_id"] == "SAT-001"


def test_console_enters_safe_mode(capsys):
    obc = OnboardComputer()
    handler = CommandHandler(obc)
    console = CommandConsole(handler)

    response = console.send_command("ENTER_SAFE_MODE")

    capsys.readouterr()

    assert response["status"] == "SUCCESS"
    assert obc.operating_mode == "SAFE_MODE"


def test_console_handles_unknown_command(capsys):
    obc = OnboardComputer()
    handler = CommandHandler(obc)
    console = CommandConsole(handler)

    response = console.send_command("UNKNOWN_COMMAND")

    output = capsys.readouterr().out

    assert response["status"] == "ERROR"
    assert response["message"] == "Unknown command"
    assert "UNKNOWN_COMMAND" in output
    assert "SATELLITE RESPONSE" in output
