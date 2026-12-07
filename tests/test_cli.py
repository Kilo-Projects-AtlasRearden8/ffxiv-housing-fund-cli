"""End-to-end tests for the CLI, run as a subprocess against temp fund files."""

import os
import subprocess
import sys

CLI = [sys.executable, "-m", "ffxiv_housing_fund"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(args, cwd=None):
    env = dict(os.environ)
    env["PYTHONPATH"] = ROOT
    return subprocess.run(CLI + args, cwd=cwd, capture_output=True, text=True, env=env)


def test_version(tmp_path):
    result = run(["--version"], cwd=str(tmp_path))
    assert result.returncode == 0
    assert "housing-fund" in result.stdout
    assert "1.0.0" in result.stdout


def test_init_creates_fund_file(tmp_path):
    fund = tmp_path / "my_fund.json"
    result = run(["init", str(fund)], cwd=str(tmp_path))
    assert result.returncode == 0
    assert fund.exists()
    assert "Housing fund ready" in result.stdout


def test_goal_weekly_add_check_flow(tmp_path):
    fund = tmp_path / "fund.json"
    assert run(["init", str(fund)], cwd=str(tmp_path)).returncode == 0
    assert run(["goal", str(fund), "20000000"], cwd=str(tmp_path)).returncode == 0
    assert run(["weekly", str(fund), "1000000"], cwd=str(tmp_path)).returncode == 0
    assert run(["add", str(fund), "12500000"], cwd=str(tmp_path)).returncode == 0
    assert run(["price", str(fund), "Goblet Medium", "20000000"], cwd=str(tmp_path)).returncode == 0

    result = run(["check", str(fund)], cwd=str(tmp_path))
    assert result.returncode == 0
    out = result.stdout
    assert "FFXIV Housing Fund" in out
    assert "20,000,000 gil" in out
    assert "12,500,000 gil" in out
    assert "62%" in out
    assert "Weeks to goal: 8" in out
    assert "Goblet Medium: 20,000,000 gil -> need 7,500,000 more" in out


def test_check_reports_affordable_plot(tmp_path):
    fund = tmp_path / "fund.json"
    run(["init", str(fund)], cwd=str(tmp_path))
    run(["add", str(fund), "25000000"], cwd=str(tmp_path))
    run(["price", str(fund), "Mist Small", "8000000"], cwd=str(tmp_path))
    result = run(["check", str(fund)], cwd=str(tmp_path))
    assert result.returncode == 0
    assert "Mist Small: 8,000,000 gil -> AFFORDABLE" in result.stdout


def test_check_reports_goal_reached(tmp_path):
    fund = tmp_path / "fund.json"
    run(["init", str(fund)], cwd=str(tmp_path))
    run(["goal", str(fund), "1000000"], cwd=str(tmp_path))
    run(["add", str(fund), "2000000"], cwd=str(tmp_path))
    result = run(["check", str(fund)], cwd=str(tmp_path))
    assert result.returncode == 0
    assert "goal reached!" in result.stdout
    assert "You have reached your savings goal!" in result.stdout


def test_default_filename_used(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    result = run(["goal", "5000000"], cwd=str(tmp_path))
    assert result.returncode == 0
    assert (tmp_path / "housing_fund.json").exists()
    result = run(["check"], cwd=str(tmp_path))
    assert result.returncode == 0
    assert "5,000,000 gil" in result.stdout


def test_negative_gil_rejected(tmp_path):
    fund = tmp_path / "fund.json"
    run(["init", str(fund)], cwd=str(tmp_path))
    result = run(["goal", str(fund), "-100"], cwd=str(tmp_path))
    assert result.returncode != 0
    assert "cannot be negative" in result.stderr


def test_unknown_command_rejected(tmp_path):
    result = run(["frobnicate"], cwd=str(tmp_path))
    assert result.returncode != 0
