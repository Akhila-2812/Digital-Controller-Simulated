# Digital Controller – Simulated ON/OFF Control System

## Objective
Specify and validate a small digital controller that produces RUN, ALARM and READY outputs from four binary inputs. The project is a software-only simulation.

## Inputs
- ENABLE: 1 permits operation; 0 disables operation.
- START: 1 requests operation; 0 makes no run request.
- STOP: 1 gives a stop command.
- FAULT: 1 indicates a fault condition.

## Outputs
- RUN: 1 only when ENABLE=1, START=1, STOP=0 and FAULT=0.
- ALARM: 1 whenever FAULT=1.
- READY: 1 when ENABLE=1, STOP=0 and FAULT=0. READY may be 1 while waiting for START.

## Boolean equations
- RUN = ENABLE AND START AND NOT STOP AND NOT FAULT
- ALARM = FAULT
- READY = ENABLE AND NOT STOP AND NOT FAULT

## Priority and assumptions
1. FAULT has highest priority and prevents RUN.
2. STOP prevents RUN even when START is active.
3. ENABLE must be active before a run request can be accepted.
4. START is treated as a present input request; this simple model does not latch or remember a previous START pulse.
5. All inputs are ideal binary values (0 or 1); sensor noise, timing delays, and physical hardware are outside the simulation.

## Design decisions
A combinational controller was selected because the task did not specify a particular application or sequential behavior. The equations are intentionally simple and testable. The Python program rejects values other than 0 and 1.

## Limitations
This is not a certified safety controller and must not be connected to real machinery. It does not model clocks, memory, debouncing, communication faults, or hardware delays. A real system would require a detailed requirements and safety review.
