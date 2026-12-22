"""
Digital Controller - Simulated ON/OFF Control System
Inputs: ENABLE, START, STOP, FAULT (each must be 0 or 1)
Outputs: RUN, ALARM, READY
Priority: FAULT > STOP > START request.
This is a software-only educational simulation.
"""

def digital_controller(enable: int, start: int, stop: int, fault: int) -> dict:
    values = (enable, start, stop, fault)
    if any(value not in (0, 1) for value in values):
        raise ValueError("All inputs must be 0 or 1.")

    run = int(bool(enable and start and not stop and not fault))
    alarm = int(bool(fault))
    ready = int(bool(enable and not stop and not fault))

    if fault:
        status = "FAULT"
    elif stop:
        status = "STOPPED"
    elif not enable:
        status = "DISABLED"
    elif run:
        status = "RUNNING"
    else:
        status = "READY - WAITING FOR START"

    return {"RUN": run, "ALARM": alarm, "READY": ready, "STATUS": status}


def main():
    print("DIGITAL CONTROLLER SIMULATION")
    print("Enter 0 or 1 for each input.")
    try:
        enable = int(input("ENABLE (0/1): "))
        start = int(input("START  (0/1): "))
        stop = int(input("STOP   (0/1): "))
        fault = int(input("FAULT  (0/1): "))
        result = digital_controller(enable, start, stop, fault)
        print("\nCONTROLLER OUTPUT")
        for key, value in result.items():
            print(f"{key}: {value}")
    except ValueError as exc:
        print(f"Input error: {exc}")


if __name__ == "__main__":
    main()
