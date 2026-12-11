from simulation.rf_link_budget import RFLinkBudget


def test_free_space_path_loss():

    link = RFLinkBudget()

    fspl = link.calculate_free_space_path_loss()

    assert fspl == 139.23


def test_received_signal_power():

    link = RFLinkBudget()

    received_power = link.calculate_received_power()

    assert received_power == -97.23


def test_positive_link_margin():

    link = RFLinkBudget()

    margin = link.calculate_link_margin()

    assert margin == 12.77


def test_invalid_distance():

    try:
        RFLinkBudget(distance_km=0)
        assert False, "Expected ValueError"
    except ValueError:
        assert True