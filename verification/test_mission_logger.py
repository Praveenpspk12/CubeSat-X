from simulation.mission_scenario import MissionLogger


def test_mission_event_logging():

    logger = MissionLogger("data/test_mission_events.log")

    logger.log_event("SYSTEM", "Satellite simulation started")
    logger.log_event("WARNING", "Battery level is low")

    events = logger.read_events()

    assert "Satellite simulation started" in events
    assert "Battery level is low" in events
    assert "SYSTEM" in events
    assert "WARNING" in events