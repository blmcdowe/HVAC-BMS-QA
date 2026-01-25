# **HVAC-BMS-QA Project**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)  
[![Pytest](https://img.shields.io/badge/Pytest-passing-brightgreen)](https://docs.pytest.org/en/latest/)  
[![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-blueviolet)](https://github.com/blmcdowe/HVAC-BMS-QA/actions)

**GitHub:** [https://github.com/blmcdowe/HVAC-BMS-QA](https://github.com/blmcdowe/HVAC-BMS-QA)  

---

## **Project Overview**
This project demonstrates **Quality Assurance testing on a simulated HVAC (Heating, Ventilation, and Air Conditioning) system**.  

**Key features:**  
- Python-based **simulation of HVAC temperature control** using proportional control logic  
- Automated **Pytest tests** to validate system behavior under different conditions  
- Generation of **visual results** showing temperature changes over time for multiple setpoints  
 

---

## **Technologies Used**
- **Python 3.10+** – Core simulation and testing  
- **Pytest** – Automated testing framework  
- **Matplotlib** – Visualization of temperature simulation  
- **Git & GitHub** – Version control and portfolio management  

---

## **Folder Structure**
````
HVAC-BMS-QA/
├── hvac_simulation.py
├── generate_graph.py
├── tests/
│   └── test_hvac_simulation.py
├── results/
│   └── multi_setpoint_output.png
├── README.md
├── .gitignore
└── LICENSE

````

---

## **Simulation Logic**
- `hvac_simulation.py` contains the function:

```python
next_temperature(current_temp, setpoint, Kp=0.5)
```
* Calculates the next temperature step based on a proportional control formula

  * Kp (default 0.5) is the proportional gain, which controls how quickly the temperature moves toward the setpoint.


* Ensures temperature stays within 50°F – 90°F

## Automated QA Tests

The Automated QA tests are located in tests/test_hvac_simulation.py

This test code(s) validates the following: 

* Temperature increases when below setpoint


* Temperature decreases when above setpoint


* Temperature remains stable at setpoint


* Temperature respects max/min limits

Run all tests locally with:

```python -m pytest tests/```

Generating Simulation Results
```Run generate_graph.py``` from the project root:

```python generate_graph.py```
Produces results/multi_setpoint_output.png showing temperature progression for multiple setpoints


## Sample Output
![HVAC Simulation Output](results/multi_setpoint_output.png)



## License
This project is licensed under the MIT License.


