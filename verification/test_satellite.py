
from satellite.onboard_computer import OnboardComputer


def test_satellite_generates_telemetry():
    obc = OnboardComputer()
    telemetry = obc.collect_telemetry()

    assert telemetry["satellite_id"] == "SAT-001"
    assert "temperature" in telemetry
    assert "battery_percentage" in telemetry
    assert "power_status" in telemetry


def test_satellite_enters_safe_mode():
    obc = OnboardComputer()
    obc.sensors.battery_percentage = 10

    telemetry = obc.collect_telemetry()

    assert telemetry["power_status"] == "CRITICAL"
    assert telemetry["operating_mode"] == "SAFE_MODE"


def test_satellite_remains_normal_with_healthy_battery():
    obc = OnboardComputer()
    obc.sensors.battery_percentage = 80

    telemetry = obc.collect_telemetry()

    assert telemetry["power_status"] == "NORMAL"
    assert telemetry["operating_mode"] == "NORMAL"


def test_fault_injector_low_battery():
    from simulation.fault_injector import FaultInjector

    obc = OnboardComputer()
    injector = FaultInjector(obc)

    telemetry = injector.inject_low_battery()

    assert telemetry["power_status"] == "CRITICAL"
    assert telemetry["operating_mode"] == "SAFE_MODE"


def test_fault_injector_high_temperature():
    from simulation.fault_injector import FaultInjector

    obc = OnboardComputer()
    injector = FaultInjector(obc)

    telemetry = injector.inject_high_temperature()

    assert telemetry["temperature"] >= 74.7
    assert telemetry["operating_mode"] == "SAFE_MODE"


def test_configurable_temperature_protection():
    obc = OnboardComputer(
        initial_temperature=50.0,
        maximum_safe_temperature=40.0
    )

    telemetry = obc.collect_telemetry()

    assert telemetry["temperature"] >= 40.0
    assert telemetry["operating_mode"] == "SAFE_MODE"


def test_satellite_normal_below_custom_temperature_limit():
    obc = OnboardComputer(
        initial_temperature=25.0,
        maximum_safe_temperature=40.0
    )

    telemetry = obc.collect_telemetry()

    assert telemetry["temperature"] < 40.0
    assert telemetry["operating_mode"] == "NORMAL"


def test_thermal_safe_mode_remains_latched():
    obc = OnboardComputer(initial_temperature=75.0)

    first_telemetry = obc.collect_telemetry()

    assert first_telemetry["operating_mode"] == "SAFE_MODE"

    # Simulate temperature returning to a safe level.
    obc.sensors.temperature = 25.0

    second_telemetry = obc.collect_telemetry()

    # Safe mode must remain active until explicitly cleared.
    assert second_telemetry["operating_mode"] == "SAFE_MODE"


def test_reject_safe_mode_exit_during_high_temperature():
    obc = OnboardComputer(initial_temperature=75.0)

    obc.collect_telemetry()

    response = obc.exit_safe_mode()

    assert response["status"] == "REJECTED"
    assert obc.operating_mode == "SAFE_MODE"


def test_safe_mode_recovery_after_thermal_fault_clears():
    obc = OnboardComputer(initial_temperature=75.0)

    obc.collect_telemetry()

    assert obc.operating_mode == "SAFE_MODE"

    # Simulate the thermal condition returning to normal.
    obc.sensors.temperature = 25.0
    obc.sensors.battery_percentage = 80.0

    response = obc.exit_safe_mode()

    assert response["status"] == "SUCCESS"
    assert obc.operating_mode == "NORMAL"
    assert obc.safe_mode_latched is False


def test_safe_mode_remains_active_after_failed_recovery():
    obc = OnboardComputer(initial_temperature=75.0)

    obc.collect_telemetry()

    # Temperature is still above the protection limit.
    response = obc.exit_safe_mode()

    assert response["status"] == "REJECTED"
    assert obc.safe_mode_latched is True
    assert obc.operating_mode == "SAFE_MODE"
