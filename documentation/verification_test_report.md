# CubeSat-X — Verification Test Report

## 1. Introduction

This document presents the verification results for the CubeSat-X Software-Defined Satellite Avionics & Mission Simulation Platform.

The purpose of verification is to evaluate whether the implemented software components behave according to their defined requirements under normal, abnormal, and invalid operating conditions.

All automated tests are performed using Python and the Pytest framework.

**Verification environment:**

- Operating System: Windows
- Programming Language: Python 3.15.2
- Testing Framework: Pytest 9.2.0
- Project Type: Software-only satellite simulation

## 2. Verification Scope

The verification activities cover:

1. Satellite onboard computer operations.
2. Sensor data collection.
3. Electrical Power System behaviour.
4. Battery and thermal safe-mode protection.
5. Safe-mode latching and recovery.
6. Telemetry packet generation and validation.
7. Simulated communication behaviour.
8. Ground station command handling.
9. Ground station dashboard output.
10. Mission configuration validation.
11. Fault injection and communication recovery.
12. RF link-budget calculations.
13. Mission event logging.
14. Command-console interaction.

## 3. Test Results

The project currently contains **41 automated tests**.

### 3.1 Command Handler Tests

**Number of tests: 8**

| Test | Expected Behaviour | Result |
|---|---|---|
| Request telemetry | Returns satellite telemetry | PASS |
| Enter safe mode | Activates safe mode | PASS |
| Exit safe mode | Returns to normal mode when permitted | PASS |
| Reject exit during critical battery | Prevents unsafe recovery | PASS |
| Unknown command | Returns an error response | PASS |
| Reject exit during high temperature | Prevents recovery during thermal fault | PASS |
| Exit after thermal recovery | Allows recovery after temperature returns to a safe level | PASS |
| Lowercase command and extra spaces | Normalizes command input before processing | PASS |

### 3.2 Communication Tests

**Number of tests: 3**

| Test | Expected Behaviour | Result |
|---|---|---|
| Valid telemetry packet | Accepts valid packet checksum | PASS |
| Corrupted telemetry packet | Detects checksum mismatch | PASS |
| Packet loss | Handles missing packet | PASS |

### 3.3 Configuration Validator Tests

**Number of tests: 7**

| Test | Expected Behaviour | Result |
|---|---|---|
| Valid configuration | Accepts valid mission configuration | PASS |
| Invalid packet-loss probability | Rejects probability outside valid range | PASS |
| Invalid battery thresholds | Rejects incorrect threshold relationship | PASS |
| Zero simulation cycles | Rejects non-positive cycle count | PASS |
| Missing communication field | Reports missing configuration field | PASS |
| Invalid configuration section type | Rejects incorrect section data type | PASS |
| Non-dictionary configuration | Rejects invalid configuration object | PASS |

### 3.4 Fault Injection Tests

**Number of tests: 2**

| Test | Expected Behaviour | Result |
|---|---|---|
| Communication failure injection | Simulates complete packet loss | PASS |
| Communication recovery | Restores original simulated communication setting | PASS |

### 3.5 Mission Logging Test

**Number of tests: 1**

| Test | Expected Behaviour | Result |
|---|---|---|
| Mission event logging | Records timestamped mission events | PASS |

### 3.6 RF Link Budget Tests

**Number of tests: 4**

| Test | Expected Behaviour | Result |
|---|---|---|
| Free-space path loss | Calculates FSPL | PASS |
| Received signal power | Calculates received power | PASS |
| Positive link margin | Identifies positive theoretical link margin | PASS |
| Invalid distance | Rejects invalid distance input | PASS |

### 3.7 Satellite Operations Tests

**Number of tests: 11**

| Test | Expected Behaviour | Result |
|---|---|---|
| Satellite telemetry generation | Generates telemetry data | PASS |
| Critical battery protection | Activates safe mode | PASS |
| Healthy battery operation | Maintains normal operating mode | PASS |
| Low-battery fault injection | Simulates low battery condition | PASS |
| High-temperature fault injection | Activates thermal protection | PASS |
| Configurable temperature protection | Uses configured temperature threshold | PASS |
| Normal temperature operation | Maintains normal mode below threshold | PASS |
| Thermal safe-mode latching | Keeps safe mode active after temperature returns to normal | PASS |
| Reject recovery during high temperature | Prevents unsafe recovery | PASS |
| Recovery after thermal fault clears | Allows safe-mode recovery when conditions are healthy | PASS |
| Failed recovery protection | Keeps safe mode active after rejected recovery | PASS |

### 3.8 Ground Station Dashboard Tests

**Number of tests: 2**

| Test | Expected Behaviour | Result |
|---|---|---|
| Display satellite telemetry | Displays satellite health parameters | PASS |
| Handle optional telemetry fields | Displays fallback values for unavailable fields | PASS |

### 3.9 Command Console Tests

**Number of tests: 3**

| Test | Expected Behaviour | Result |
|---|---|---|
| Send telemetry command | Displays command and satellite response | PASS |
| Enter safe mode | Successfully requests safe-mode activation | PASS |
| Handle unknown command | Displays the error response | PASS |

## 4. Verification Summary

| Verification Category | Total Tests | Passed | Failed |
|---|---:|---:|---:|
| Command Handler | 8 | 8 | 0 |
| Communication | 3 | 3 | 0 |
| Configuration Validator | 7 | 7 | 0 |
| Fault Injection | 2 | 2 | 0 |
| Mission Logging | 1 | 1 | 0 |
| RF Link Budget | 4 | 4 | 0 |
| Satellite Operations | 11 | 11 | 0 |
| Ground Station Dashboard | 2 | 2 | 0 |
| Command Console | 3 | 3 | 0 |
| **Total** | **41** | **41** | **0** |

### Latest Automated Test Execution

Command:

```powershell
python -m pytest -v -p no:cacheprovider
```

Latest recorded result:

```text
============================= test session starts =============================
collected 41 items

============================= 41 passed in 0.33s ==============================
```

<text style="font-weight:600">Overall verification result: PASS</text>

## 5. Mission Simulation Observations

The integrated mission simulator demonstrates:

- Configurable mission initialization.
- Mission configuration validation.
- Satellite telemetry collection.
- Battery and temperature monitoring.
- Safe-mode activation and latching.
- Explicit safe-mode recovery with safety checks.
- Telemetry packet generation.
- CRC32 checksum validation.
- Simulated communication failures and recovery.
- Ground station telemetry reception.
- Dashboard telemetry display.
- Command-console interaction.
- Timestamped mission event logging.

The simulator has been executed using a 10-cycle demonstration mission.

Communication outcomes are probabilistic because packet loss and corruption are simulated.

## 6. RF Link Budget Observations

The illustrative RF link-budget model uses the following assumptions:

| Parameter | Value |
|---|---:|
| Operating Frequency | 437 MHz |
| Distance | 500 km |
| Transmitter Power | 30 dBm |
| Transmitting Antenna Gain | 2 dBi |
| Receiving Antenna Gain | 12 dBi |
| Other Losses | 2 dB |
| Receiver Sensitivity | -110 dBm |
| Free-Space Path Loss | Approximately 139.23 dB |
| Received Signal Power | Approximately -97.23 dBm |
| Link Margin | Approximately +12.77 dB |

The calculated positive link margin indicates theoretical feasibility under the selected assumptions.

These calculations are illustrative and do not establish actual satellite communication performance.

## 7. Known Limitations

The current project is a software-only simulation.

The following activities have not been performed:

- Physical satellite hardware testing.
- Actual RF transmission or reception.
- Hardware-in-the-loop verification.
- Real UART, SPI, I2C, CAN, or RS-422 interface testing.
- FPGA implementation or testing.
- Flight-qualified firmware validation.
- Environmental or thermal chamber testing.

The 41 passing tests demonstrate software behaviour within the implemented test scope. They do not establish complete requirements coverage or spacecraft qualification.

## 8. Conclusion

The CubeSat-X software simulation has successfully passed all 41 automated verification tests, with zero reported failures in the latest test execution.

The verification activities demonstrate the implemented behaviour of the simulated satellite subsystems, communication functions, command handling, configuration validation, fault handling, ground-station interfaces, and RF link-budget calculations.

The results establish successful software-level verification within the defined simulation scope. They do not establish hardware qualification, flight readiness, or operational satellite performance.