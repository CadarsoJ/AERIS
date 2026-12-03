#!/usr/bin/env python3
"""AERIS flight simulator: streams telemetry over a serial port.

Phase 1 text format (temporary, replaced by a binary protocol in Phase 2):
    TLM,<seq>,<altitude_m>,<airspeed_kmh>,<temp_decicelsius>\n
"""
import argparse
import random
import time

import serial

CLIMB_S, CRUISE_S, DESCENT_S = 60, 120, 60   # compressed flight, in seconds
CRUISE_ALT_M, CRUISE_SPD_KMH, INITIAL_SPD_KMH = 10_000, 850, 250


def isa_temperature_c(alt_m: float) -> float:
    """International Standard Atmosphere: -6.5 C/km up to 11 km, then constant."""
    return 15.0 - 0.0065 * alt_m if alt_m < 11_000 else -56.5


def flight_profile(t: float) -> tuple[float, float]:
    """Return (altitude_m, airspeed_kmh) at time t, looping the flight."""
    total = CLIMB_S + CRUISE_S + DESCENT_S
    t = t % total
    span = CRUISE_SPD_KMH - INITIAL_SPD_KMH
    if t < CLIMB_S:
        f = t / CLIMB_S
    elif t < CLIMB_S + CRUISE_S:
        f = 1.0
    else:
        f = (total - t) / DESCENT_S
    return CRUISE_ALT_M * f, INITIAL_SPD_KMH + span * f


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--port", required=True, help="e.g. /tmp/aeris_sim")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--rate", type=float, default=10.0, help="samples per second")
    ap.add_argument("--seed", type=int, default=42, help="reproducible noise")
    args = ap.parse_args()

    random.seed(args.seed)
    period = 1.0 / args.rate
    seq = 0
    start = time.monotonic()
    next_deadline = start

    with serial.Serial(args.port, args.baud) as port:
        while True:
            t = time.monotonic() - start
            alt, spd = flight_profile(t)
            alt += random.gauss(0, 2.0)
            spd += random.gauss(0, 1.5)
            temp = isa_temperature_c(alt) + random.gauss(0, 0.2)

            line = f"TLM,{seq},{round(alt)},{round(spd)},{round(temp * 10)}\n"
            port.write(line.encode("ascii"))
            print(line, end="")

            seq += 1
            next_deadline += period          # fixed-rate loop, no drift
            time.sleep(max(0.0, next_deadline - time.monotonic()))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
