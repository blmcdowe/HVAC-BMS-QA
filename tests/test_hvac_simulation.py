import pytest
from hvac_simulation import next_temperature


def test_temp_increase():

    current_temp = 68
    setpoint = 72
    next_temp = next_temperature(current_temp, setpoint)
    assert next_temp > current_temp, f"Expected temperature to increase from {current_temp}°F"

def test_temp_decrease():

    current_temp = 75
    setpoint = 72
    next_temp = next_temperature(current_temp, setpoint)
    assert next_temp < current_temp, f"Expected temperature to decrease from {current_temp}°F"

def test_temp_stable():

    current_temp = 72
    setpoint = 72
    next_temp = next_temperature(current_temp, setpoint)
    assert next_temp == current_temp, f"Expected temperature to remain at {current_temp}°F"



def test_temp_max_limit():

    current_temp = 100
    setpoint = 120
    next_temp = next_temperature(current_temp, setpoint)
    assert next_temp <= 90, f"Temperature exceeded max limit: {next_temp}°F"

def test_temp_min_limit():

    current_temp = 40
    setpoint = 30
    next_temp = next_temperature(current_temp, setpoint)
    assert next_temp >= 50, f"Temperature went below min limit: {next_temp}°F"
