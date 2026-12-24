# Digital Controller – Python and Verilog Simulation

## Project Overview
This project demonstrates a Digital Controller using Python and Verilog HDL. It simulates how control inputs determine system outputs under different operating conditions.

## Task 1 – Python Simulation
- Implemented digital control logic using Python.
- Tested different input combinations.
- Created a truth table with 16 input combinations.
- Verified functionality using automated test cases.

## Task 2 – Verilog Simulation
- Designed a digital controller using Verilog HDL.
- Implemented RUN, ALARM and READY outputs.
- Defined four controller status conditions.
- Verified the design using a SystemVerilog testbench.

## Inputs
- ENABLE
- START
- STOP
- FAULT

## Outputs
- RUN
- ALARM
- READY
- STATUS

## Status Codes

| Status | Meaning |
|---|---|
| 00 | DISABLED |
| 01 | READY |
| 10 | RUNNING |
| 11 | FAULT |

## Technologies Used
- Python
- Verilog HDL
- SystemVerilog
- Icarus Verilog 12.0
- EDA Playground
- CSV

## Project Files

### Python
- `digital_controller.py`
- `test_digital_controller.py`
- `logic_specification.md`
- `truth_table.csv`
- `actual_test_run.txt`

### Verilog
- `digital_controller.v`
- `testbench.sv`
- `assumptions_and_decisions.md`
- `validation_evidence.txt`

## Validation Results
- Python automated tests passed.
- Verilog simulation completed successfully.
- Four Verilog test scenarios were verified.

## Limitations
This is an educational simulation project. No physical hardware implementation is included. The Verilog controller uses combinational logic and does not store previous states.

## Conclusion
This project demonstrates basic digital logic design, Python programming, Verilog HDL implementation and simulation-based verification.
