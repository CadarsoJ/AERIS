# AERIS — Aircraft Environmental & Real-time Information System

An educational, avionics-inspired telemetry monitoring system. A Python flight
simulator streams telemetry to an embedded target running FreeRTOS, which
validates the data, detects anomalies and reports alerts to a dashboard.

**Status:** under development (Phase 0 of 6: preparation).

## Goals

- Practice real-time embedded design: tasks, priorities and queues with FreeRTOS.
- Implement a robust binary protocol with CRC and resynchronisation.
- Detect out-of-range values and data faults on the embedded side.
- Measure and document end-to-end latency.

## Planned architecture

    Simulator (Python) --UART--> Firmware (C / FreeRTOS) --UART--> Dashboard (Python)
                                  RX task -> Processing task -> TX task

## Repository layout

    firmware/    Embedded C code (core, drivers, tests, POSIX and STM32 ports)
    simulator/   Flight telemetry generator and fault injector
    dashboard/   Real-time monitoring dashboard
    docs/        Requirements, architecture, protocol and results

## Documentation

- [Requirements](docs/requirements.md)

## Roadmap

- [x] Phase 0: Repository, requirements and toolchain
- [ ] Phase 1: Minimal end-to-end data flow
- [ ] Phase 2: Protocol, unit tests and CI
- [ ] Phase 3: Flight logic and fault injection
- [ ] Phase 4: Dashboard and latency metrics
- [ ] Phase 5: Hardware / emulation (STM32, Renode)
- [ ] Phase 6: Polish and v1.0 release

## License

MIT
