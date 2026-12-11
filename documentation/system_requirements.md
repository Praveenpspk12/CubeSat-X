# CubeSat-X — System Requirements and Verification Matrix

## 1. Purpose

This document defines the functional requirements of the CubeSat-X software simulation and identifies the verification methods and test evidence used to evaluate each requirement.

The requirements are illustrative project requirements created for educational systems-engineering practice. They are not derived from an actual spacecraft mission specification.

## 2. System Requirements

| ID | Subsystem | Requirement |
|---|---|---|
| SYS-001 | Onboard Computer | The system shall collect simulated satellite sensor readings and generate telemetry data. |
| SYS-002 | Power System | The system shall classify battery status as NORMAL, LOW, or CRITICAL. |
| SYS-003 | Power System | The system shall activate and latch safe mode when the battery reaches the critical threshold. |
| SYS-004 | Thermal Monitoring | The onboard computer shall activate and latch safe mode when simulated temperature reaches the configured protection threshold. |
| SYS-005 | Telemetry | The system shall serialize telemetry data into a JSON payload. |
| SYS-006 | Telemetry | The system shall generate a CRC32 checksum for each telemetry payload. |
| SYS-007 | Communication | The communication channel shall simulate transmission latency, packet loss, and data corruption. |
| SYS-008 | Ground Station | The ground station shall validate received telemetry packets before accepting them. |
| SYS-009 | Ground Station | The dashboard shall display received satellite health parameters and handle optional telemetry fields. |
| SYS-010 | Command Handling | The command handler shall process supported satellite commands and reject unknown commands. |
| SYS-011 | RF Analysis | The system shall calculate theoretical free-space path loss, received signal power, and link margin. |
| SYS-012 | Fault Injection | The system shall support simulated abnormal battery, temperature, and communication conditions, including communication recovery. |
| SYS-013 | Mission Logging | The system shall record mission startup, telemetry reception, communication failures, and mission completion events. |
| SYS-014 | Configuration Management | The system shall validate required mission configuration fields, data types, and parameter ranges before initializing satellite subsystems. |
| SYS-015 | Safe-Mode Management | The system shall reject safe-mode recovery while critical battery or unsafe temperature conditions remain active. |
| SYS-016 | Safe-Mode Management | The system shall allow safe-mode recovery after the relevant safety conditions have returned to acceptable levels. |

## 3. Verification Matrix

| Requirement ID | Verification Method | Current Evidence |
|---|---|---|
| SYS-001 | Software Test | `verification/test_satellite.py` |
| SYS-002 | Software Test | Power-status logic and `verification/test_satellite.py` |
| SYS-003 | Software Test | `verification/test_satellite.py` |
| SYS-004 | Software Test | `verification/test_satellite.py` |
| SYS-005 | Software Test | `verification/test_communication.py` |
| SYS-006 | Software Test | `verification/test_communication.py` |
| SYS-007 | Software Test | `verification/test_communication.py`, `verification/test_fault_injection.py` |
| SYS-008 | Software Test and Demonstration | `verification/test_communication.py` and mission execution |
| SYS-009 | Software Test | `test_dashboard.py` |
| SYS-010 | Software Test | `verification/test_command_handler.py`, `test_command_console.py` |
| SYS-011 | Software Test | `verification/test_rf_link_budget.py` |
| SYS-012 | Software Test | `verification/test_satellite.py`, `verification/test_fault_injection.py` |
| SYS-013 | Software Test and Demonstration | `verification/test_mission_logger.py` and mission execution |
| SYS-014 | Software Test | `verification/test_config_validator.py` |
| SYS-015 | Software Test | `verification/test_satellite.py`, `verification/test_command_handler.py` |
| SYS-016 | Software Test | `verification/test_satellite.py`, `verification/test_command_handler.py` |

## 4. Verification Summary

Latest automated verification results:

- Total automated tests: 41
- Passed tests: 41
- Failed tests: 0
- Verification framework: Pytest
- Verification scope: Software-level testing
- Python version: 3.15.2

Command used:

```powershell
python -m pytest -v -p no:cacheprovider
```

Latest recorded result:

```text
41 passed in 0.33s
```

The test suite includes satellite operations, command handling, configuration validation, RF link-budget calculations, communication behaviour, fault injection, mission logging, dashboard output, and command-console behaviour.

## 5. Verification Limitations

Verification is currently performed through Python software tests and simulation outputs.

No physical satellite hardware, RF transmission equipment, embedded interfaces, or environmental test facilities have been used.

The results demonstrate software behaviour only. They do not establish flight readiness, hardware performance, or compliance with spacecraft qualification standards.

The RF link-budget calculations use illustrative assumptions and do not represent measured communication performance.

Safe-mode behaviour and fault recovery are simulated in software. They have not been validated against actual spacecraft hardware or a flight operating environment.

## 6. Future Verification Activities

- Expand requirements-to-test traceability.
- Add tests for additional command parameters and invalid command inputs.
- Verify safe-mode entry and recovery under additional combinations of fault conditions.
- Test configurable mission parameters and boundary conditions.
- Add telemetry boundary-condition and malformed-packet tests.
- Improve verification coverage for subsystem interfaces.
- Introduce hardware-in-the-loop verification if suitable equipment becomes available.
- Investigate embedded communication interfaces such as UART, SPI, I2C, CAN, and RS-422.
- Evaluate test coverage and identify untested software paths.
- Develop formal verification procedures and acceptance criteria for future hardware integration.