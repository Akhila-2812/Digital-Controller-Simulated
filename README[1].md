# Digital Controller (Simulated)

A beginner-friendly Python simulation of a digital ON/OFF controller.

## Files
- `digital_controller.py` – interactive controller simulation
- `test_digital_controller.py` – automated validation tests
- `logic_specification.md` – inputs, outputs, equations, assumptions and limitations
- `truth_table.csv` – all 16 input combinations
- `validation_evidence.txt` – representative validation cases and test instructions

## Run the simulation
1. Install Python 3 if it is not already installed.
2. Open a terminal in this folder.
3. Run: `python digital_controller.py`
4. Enter 0 or 1 for ENABLE, START, STOP and FAULT.

## Run validation
Run: `python -m unittest -v`

## Example demonstration
Inputs: ENABLE=1, START=1, STOP=0, FAULT=0
Expected outputs: RUN=1, ALARM=0, READY=1, STATUS=RUNNING

Inputs: ENABLE=1, START=1, STOP=0, FAULT=1
Expected outputs: RUN=0, ALARM=1, READY=0, STATUS=FAULT

## Scope
This is a software-only educational simulation, not a real-world safety controller.
