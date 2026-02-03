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
├── core/
│   ├── __init__.py        
│   └── hvac_simulation.py 
├── tests/
│   └── test_hvac_simulation.py 
├── results/
│   └── multi_setpoint_output.png
├── generate_graph.py
├── README.md            
├── LICENSE
└── .gitignore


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

### Example graph output:

![Sample Output](results/multi_setpoint_output.png)

## Docker Verification

This project is fully Docker-verified, ensuring a clean, reproducible environment for testing. Docker allows the HVAC-BMS-QA simulation and Pytest automation to run independently of your local machine configuration.

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed
- Basic familiarity with PowerShell, Terminal, or Command Prompt

### Build the Docker Image
From the project root (`HVAC-BMS-QA/`), run:

```powershell```

```docker build -t hvac-bms-qa .```

This command will:

Use Python 3.11 in a slim Linux container

Copy the project files into the container

Install dependencies (pytest, matplotlib)

Run Tests in Docker
After building the image, execute the tests with:

docker run --rm hvac-bms-qa
Expected output:

=========================== test session starts ============================

collected 1 item

`tests/test_hvac_simulation.py`::test_example PASSED
Notes
The PYTHONPATH environment is set in the Dockerfile to include the project root, ensuring Python can find the `core.hvac_simulation` package.

All test results and graphs will be stored in the results/ folder.

This approach ensures the project is CI/CD-ready and portable across different systems.


## Test Case Documentation

The HVAC-BMS-QA project includes structured automated tests using **Pytest**. These tests validate the HVAC simulation logic and ensure accurate temperature control across multiple setpoints.

### Test Cases

| Test Case ID | Test Case Name / Description | Preconditions | Test Steps | Expected Result | Actual Result | Pass/Fail | Notes |
|--------------|----------------------------|---------------|------------|----------------|---------------|-----------|-------|
| TC_HVAC_01 | Verify next_temperature calculation | `core.hvac_simulation` module loaded | 1. Provide initial temperature (e.g., 70°F) and setpoint (75°F)<br>2. Call `core.hvac_simulation.next_temperature(current_temp, setpoint)`<br>3. Observe returned temperature | Temperature moves correctly toward setpoint based on proportional gain `kp=0.5` | Fill after execution | Pass/Fail | Basic functional test for single-step temperature adjustment |
| TC_HVAC_02 | Multi-setpoint sequence validation | Module loaded | 1. Provide a sequence of setpoints: 70 → 75 → 72 → 78<br>2. Call `next_temperature()` iteratively<br>3. Record temperatures | Temperature adjusts correctly for each setpoint | Fill after execution | Pass/Fail | Tests dynamic changes over multiple cycles |
| TC_HVAC_03 | Output graph generation | `results/` folder exists | 1. Run `generate_graph.py`<br>2. Check output file created in `results/` | Graph image (`multi_setpoint_output.png`) created correctly in `results/` | Fill after execution | Pass/Fail | Verify file creation and folder path |
| TC_HVAC_04 | Extreme setpoint validation | Module loaded | 1. Provide extreme setpoints (e.g., 50°F → 90°F)<br>2. Call `next_temperature()` | Temperature moves toward setpoints without overshooting or errors | Fill after execution | Pass/Fail | Checks behavior with unusual/high-range inputs |
| TC_HVAC_05 | Invalid input handling | Module loaded | 1. Provide invalid inputs (e.g., string or None)<br>2. Call `next_temperature()` | Function raises appropriate error or handles gracefully | Fill after execution | Pass/Fail | Ensures robustness and error handling |

### Notes
- All test cases are automated using Pytest and can be executed locally or via Docker.  
- Tests cover core logic validation, multi-setpoint sequences, and graphical output verification.  
- This document can be extended with additional test cases as the simulation expands.  
- Test IDs are structured for easy tracking and integration with QA tools like Jira or TestRail.

## License
This project is licensed under the MIT License.


