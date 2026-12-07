"""Tests for local JSON storage."""

import os

from ffxiv_housing_fund.storage import StorageError, default_fund, load, save


def test_default_fund_shape():
    fund = default_fund()
    assert fund == {
        "goal_gil": 0,
        "current_gil": 0,
        "weekly_savings": 0,
        "plot_prices": {},
    }


def test_missing_file_starts_empty(tmp_path):
    fund = load(str(tmp_path / "nonexistent.json"))
    assert fund == default_fund()


def test_save_and_load_roundtrip(tmp_path):
    path = tmp_path / "fund.json"
    fund = {
        "goal_gil": 20000000,
        "current_gil": 12500000,
        "weekly_savings": 1000000,
        "plot_prices": {"Goblet Medium": 20000000, "Mist Small": 8000000},
    }
    save(str(path), fund)
    assert os.path.exists(path)
    assert not os.path.exists(str(path) + ".tmp")
    loaded = load(str(path))
    assert loaded == fund


def test_atomic_write_on_existing_file(tmp_path):
    path = tmp_path / "fund.json"
    save(str(path), default_fund())
    save(str(path), {"goal_gil": 5000000, "current_gil": 0, "weekly_savings": 0, "plot_prices": {}})
    loaded = load(str(path))
    assert loaded["goal_gil"] == 5000000


def test_negative_values_rejected(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('{"goal_gil": -100, "current_gil": 0, "weekly_savings": 0, "plot_prices": {}}')
    try:
        load(str(path))
    except StorageError as exc:
        assert "goal_gil" in str(exc)
    else:
        raise AssertionError("expected StorageError for negative goal_gil")


def test_non_integer_values_rejected(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('{"goal_gil": "lots", "current_gil": 0, "weekly_savings": 0, "plot_prices": {}}')
    try:
        load(str(path))
    except StorageError:
        pass
    else:
        raise AssertionError("expected StorageError for non-integer goal_gil")


def test_bool_values_rejected(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('{"goal_gil": true, "current_gil": 0, "weekly_savings": 0, "plot_prices": {}}')
    try:
        load(str(path))
    except StorageError:
        pass
    else:
        raise AssertionError("expected StorageError for boolean goal_gil")


def test_invalid_plot_prices_rejected(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text(
        '{"goal_gil": 0, "current_gil": 0, "weekly_savings": 0, "plot_prices": {"Goblet Medium": "expensive"}}'
    )
    try:
        load(str(path))
    except StorageError as exc:
        assert "Goblet Medium" in str(exc)
    else:
        raise AssertionError("expected StorageError for bad plot price")


def test_empty_plot_price_name_rejected(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('{"goal_gil": 0, "current_gil": 0, "weekly_savings": 0, "plot_prices": {"": 100}}')
    try:
        load(str(path))
    except StorageError:
        pass
    else:
        raise AssertionError("expected StorageError for empty plot price name")


def test_json_malformed_rejected(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{not valid json")
    try:
        load(str(path))
    except StorageError:
        pass
    else:
        raise AssertionError("expected StorageError for malformed JSON")


def test_plot_prices_stripped_and_sorted_on_save(tmp_path):
    path = tmp_path / "fund.json"
    save(str(path), {"goal_gil": 0, "current_gil": 0, "weekly_savings": 0, "plot_prices": {"  Mist Small  ": 8000000}})
    loaded = load(str(path))
    assert loaded["plot_prices"] == {"Mist Small": 8000000}
    raw = path.read_text()
    assert raw.startswith("{\n  \"current_gil\"")  # sort_keys puts current_gil first
