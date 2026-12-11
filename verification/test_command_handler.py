
from satellite.onboard_computer import OnboardComputer
from communication.command_handler import CommandHandler


def test_request_telemetry_command():

    obc = OnboardComputer()
    handler = CommandHandler(obc)

    response = handler.process_command("REQUEST_TELEMETRY")

    assert response["status"] == "SUCCESS"
    assert response["message"] == "Telemetry collected"
    assert "data" in response
    assert response["data"]["satellite_id"] == "SAT-001"


def test_enter_safe_mode_command():

    obc = OnboardComputer()
    handler = CommandHandler(obc)

    response = handler.process_command("ENTER_SAFE_MODE")

    assert response["status"] == "SUCCESS"
    assert obc.operating_mode == "SAFE_MODE"


def test_exit_safe_mode_command():

    obc = OnboardComputer()
    handler = CommandHandler(obc)

    obc.operating_mode = "SAFE_MODE"

    response = handler.process_command("EXIT_SAFE_MODE")

    assert response["status"] == "SUCCESS"
    assert obc.operating_mode == "NORMAL"


def test_reject_exit_during_critical_battery():

    obc = OnboardComputer()
    handler = CommandHandler(obc)

    obc.power_system.safe_mode = True
    obc.power_system.power_status = "CRITICAL"
    obc.operating_mode = "SAFE_MODE"

    response = handler.process_command("EXIT_SAFE_MODE")

    assert response["status"] == "REJECTED"
    assert obc.operating_mode == "SAFE_MODE"


def test_unknown_command():

    obc = OnboardComputer()
    handler = CommandHandler(obc)

    response = handler.process_command("INVALID_COMMAND")

    assert response["status"] == "ERROR"
    assert response["message"] == "Unknown command"


def test_reject_exit_during_high_temperature():

    obc = OnboardComputer(initial_temperature=75.0)
    handler = CommandHandler(obc)

    obc.collect_telemetry()

    response = handler.process_command("EXIT_SAFE_MODE")

    assert response["status"] == "REJECTED"
    assert obc.operating_mode == "SAFE_MODE"


def test_exit_safe_mode_after_thermal_recovery():

    obc = OnboardComputer(initial_temperature=75.0)
    handler = CommandHandler(obc)

    obc.collect_telemetry()

    # Simulate the thermal condition returning to normal.
    obc.sensors.temperature = 25.0
    obc.sensors.battery_percentage = 80.0

    response = handler.process_command("EXIT_SAFE_MODE")

    assert response["status"] == "SUCCESS"
    assert obc.operating_mode == "NORMAL"
    assert obc.safe_mode_latched is False


def test_command_accepts_lowercase_and_extra_spaces():

    obc = OnboardComputer()
    handler = CommandHandler(obc)

    response = handler.process_command("  request_telemetry  ")

    assert response["status"] == "SUCCESS"
    assert response["message"] == "Telemetry collected"
