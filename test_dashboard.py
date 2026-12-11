
from ground_station.dashboard import TelemetryDashboard


def test_dashboard_displays_satellite_telemetry(capsys):
    dashboard = TelemetryDashboard()

    telemetry = {
        "satellite_id": "SAT-001",
        "temperature": 25.2,
        "battery_voltage": 8.1,
        "battery_percentage": 95.5,
        "power_status": "NORMAL",
        "operating_mode": "NORMAL"
    }

    dashboard.display(telemetry)

    output = capsys.readouterr().out

    assert "CUBESAT-X GROUND STATION" in output
    assert "SAT-001" in output
    assert "25.2" in output
    assert "8.1" in output
    assert "95.5" in output
    assert "NORMAL" in output


def test_dashboard_handles_optional_fields(capsys):
    dashboard = TelemetryDashboard()

    telemetry = {
        "satellite_id": "SAT-002",
        "temperature": 30.0,
        "battery_percentage": 80.0
    }

    dashboard.display(telemetry)

    output = capsys.readouterr().out

    assert "SAT-002" in output
    assert "30.0" in output
    assert "80.0" in output
    assert "N/A" in output
