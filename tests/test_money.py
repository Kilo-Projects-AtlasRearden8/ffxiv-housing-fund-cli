"""Tests for the money math helpers."""

from ffxiv_housing_fund.money import can_afford, progress_percent, shortfall, weeks_to_goal


def test_weeks_to_goal_exact():
    assert weeks_to_goal(current_gil=1000000, goal_gil=5000000, weekly_savings=1000000) == 4


def test_weeks_to_goal_partial_week_counts_as_full():
    assert weeks_to_goal(current_gil=1000000, goal_gil=5000001, weekly_savings=1000000) == 5


def test_weeks_to_goal_already_met():
    assert weeks_to_goal(current_gil=20000000, goal_gil=20000000, weekly_savings=0) == 0


def test_weeks_to_goal_never_with_no_savings():
    assert weeks_to_goal(current_gil=1000000, goal_gil=20000000, weekly_savings=0) is None


def test_weeks_to_goal_negative_savings_rejected():
    assert weeks_to_goal(current_gil=1000000, goal_gil=20000000, weekly_savings=-100) is None


def test_can_afford_true_and_false():
    assert can_afford(current_gil=20000000, price=20000000) is True
    assert can_afford(current_gil=19999999, price=20000000) is False
    assert can_afford(current_gil=0, price=0) is True


def test_shortfall():
    assert shortfall(current_gil=12500000, price=20000000) == 7500000
    assert shortfall(current_gil=20000000, price=20000000) == 0
    assert shortfall(current_gil=30000000, price=20000000) == 0


def test_progress_percent_capped_at_100():
    assert progress_percent(current_gil=10000000, goal_gil=20000000) == 50
    assert progress_percent(current_gil=30000000, goal_gil=20000000) == 100
    assert progress_percent(current_gil=0, goal_gil=0) == 100
    assert progress_percent(current_gil=1, goal_gil=3) == 33
