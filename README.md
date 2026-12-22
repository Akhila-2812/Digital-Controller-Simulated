# Digital Controller Simulation using Python

## Project Overview
This project demonstrates a basic digital controller using Python and Boolean logic. It simulates how control inputs determine system outputs under different operating conditions.

## Objectives
- Understand digital control logic.
- Implement Boolean expressions using Python.
- Test different input combinations.
- Validate the controller through automated testing.

## Inputs
- **ENABLE:** Enables the controller.
- **START:** Requests system operation.
- **STOP:** Stops system operation.
- **FAULT:** Indicates a fault condition.

## Outputs
- **RUN:** Indicates whether the system is running.
- **ALARM:** Indicates a fault condition.
- **READY:** Indicates system readiness.

## Boolean Logic

- RUN = ENABLE AND START AND NOT STOP AND NOT FAULT
- ALARM = FAULT
- READY = ENABLE AND NOT STOP AND NOT FAULT

## Features
- Interactive command-line simulation.
- Fault and STOP condition handling.
- Complete truth table with 16 input combinations.
- Automated test cases.
- Validation evidence.

## Technologies Used
- Python
- Boolean Logic
- CSV

## How to Run

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in a terminal.
4. Run the simulation:

```bash
py digital_controller.py
```

5. Run automated tests:

```bash
py -m unittest -v
```

## Testing Results

All 6 automated test cases passed successfully.

The simulation was tested for normal operation, STOP, FAULT, DISABLED and invalid input conditions.

## Project Files
- `digital_controller.py` – Main simulation program.
- `test_digital_controller.py` – Automated tests.
- `logic_specification.md` – Logic assumptions and design.
- `truth_table.csv` – All 16 input combinations.
- `validation_evidence.txt` – Validation details.
- `actual_test_run.txt` – Test execution evidence.

## Limitations
This is an educational software simulation only. It is not connected to physical hardware and is not intended for real-world safety control.

## Author
Akhila-2812

**Project:** Digital Controller Simulation
