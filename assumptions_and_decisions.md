
# Assumptions and Design Decisions

## Project
Digital Controller – Verilog Simulation

## Assumptions
1. ENABLE controls whether the controller is active.
2. RUN becomes HIGH when ENABLE and START are HIGH, while STOP and FAULT are LOW.
3. ALARM becomes HIGH whenever FAULT is HIGH.
4. READY becomes HIGH when ENABLE is HIGH, RUN is LOW and FAULT is LOW.
5. STATUS represents the current controller condition.

## Status Codes

| STATUS | Meaning |
|---|---|
| 00 | DISABLED |
| 01 | READY |
| 10 | RUNNING |
| 11 | FAULT |

## Design Decisions
- Verilog HDL is used for the controller design.
- Combinational logic is used for output generation.
- A separate testbench is used for verification.
- Icarus Verilog 12.0 is used for simulation.
- Four input scenarios are tested.

## Limitations
- This is a software simulation only.
- No physical hardware is connected.
- The controller does not use clock-based or stored states.
- Only four test scenarios are demonstrated.
