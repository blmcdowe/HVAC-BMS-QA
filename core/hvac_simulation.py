

def next_temperature(current_temp: float, setpoint: float, Kp: float = 0.5) -> float:

    error = setpoint - current_temp
    adjustment = Kp * error
    next_temp = current_temp + adjustment

    if next_temp > 90:  # max temp
        next_temp = 90
    elif next_temp < 50:  # min temp
        next_temp = 50

    return round(next_temp, 2)

if __name__ == "__main__":
    current_temp = 68
    setpoint = 72
    for step in range(10):
        current_temp = next_temperature(current_temp, setpoint)
        print(f"Step {step + 1}: Temperature = {current_temp}°F")
