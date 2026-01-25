import matplotlib.pyplot as plt
from hvac_simulation import next_temperature
import os

# Multiple setpoints to simulate
setpoints = [68, 72, 76]
initial_temp = 65
steps = 10

# Prepare the plot
plt.figure(figsize=(8, 5))

for sp in setpoints:
    temps = []
    current_temp = initial_temp
    for _ in range(steps):
        current_temp = next_temperature(current_temp, sp)
        temps.append(current_temp)

    plt.plot(range(1, steps + 1), temps, marker='o', label=f"Setpoint {sp}°F")

plt.title("HVAC Temperature Simulation for Multiple Setpoints")
plt.xlabel("Step")
plt.ylabel("Temperature (°F)")
plt.legend()
plt.grid(True)

# Save file in the same folder as this script
script_dir = os.path.dirname(__file__)
output_path = os.path.join(script_dir, "multi_setpoint_output.png")
plt.savefig(output_path)

plt.show()
