
import copy
import pytest

from simulation.config_validator import MissionConfigValidator


@pytest.fixture
def valid_config():
    """Return a valid CubeSat-X mission configuration."""

    return {
        "satellite_id": "SAT-001",
        "mission_name": "Test Mission",
        "simulation_cycles": 10,
        "communication": {
            "latency": 0,
            "packet_loss_probability": 0.05,
            "corruption_probability": 0.02
        },
        "battery": {
            "initial_percentage": 100,
            "initial_voltage": 8.2,
            "low_threshold": 30,
            "critical_threshold": 15
        },
        "temperature": {
            "initial_celsius": 25,
            "maximum_safe_temperature": 60
        }
    }


def test_valid_configuration(valid_config):
    assert MissionConfigValidator.validate(valid_config) is True


def test_invalid_packet_loss_probability(valid_config):
    config = copy.deepcopy(valid_config)
    config["communication"]["packet_loss_probability"] = 1.5

    with pytest.raises(ValueError, match="packet_loss_probability"):
        MissionConfigValidator.validate(config)


def test_invalid_battery_thresholds(valid_config):
    config = copy.deepcopy(valid_config)
    config["battery"]["critical_threshold"] = 30
    config["battery"]["low_threshold"] = 15

    with pytest.raises(ValueError, match="Critical battery threshold"):
        MissionConfigValidator.validate(config)


def test_zero_simulation_cycles(valid_config):
    config = copy.deepcopy(valid_config)
    config["simulation_cycles"] = 0

    with pytest.raises(ValueError, match="positive integer"):
        MissionConfigValidator.validate(config)


def test_missing_communication_field(valid_config):
    config = copy.deepcopy(valid_config)
    del config["communication"]["packet_loss_probability"]

    with pytest.raises(
        ValueError,
        match="communication.packet_loss_probability"
    ):
        MissionConfigValidator.validate(config)


def test_invalid_configuration_section_type(valid_config):
    config = copy.deepcopy(valid_config)
    config["battery"] = []

    with pytest.raises(ValueError, match="must be a dictionary"):
        MissionConfigValidator.validate(config)


def test_configuration_must_be_dictionary():
    with pytest.raises(ValueError, match="must be a dictionary"):
        MissionConfigValidator.validate([])
