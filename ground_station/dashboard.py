import json


class TelemetryDashboard:
    """
    Displays satellite telemetry in a readable format.
    """

    def display(self, telemetry_payload):

        data = telemetry_payload

        print("\n" + "=" * 45)
        print("       CUBESAT-X GROUND STATION")
        print("=" * 45)

        print(f"Satellite ID       : {data['satellite_id']}")
        print(f"Temperature        : {data['temperature']} °C")
        print(f"Battery Voltage    : {data.get('battery_voltage', 'N/A')} V")
        print(f"Battery Percentage : {data['battery_percentage']} %")
        print(f"Power Status       : {data.get('power_status', 'N/A')}")
        print(f"Operating Mode     : {data.get('operating_mode', 'N/A')}")

        print("=" * 45)