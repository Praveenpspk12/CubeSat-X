# CubeSat-X: Software-Defined Satellite Avionics & Mission Simulation Platform

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Tests](https://img.shields.io/badge/Verification-41%20Passed-success)
![Project](https://img.shields.io/badge/Project-Software%20Simulation-orange)

## Project Overview

**CubeSat-X** is a Python-based satellite avionics and mission simulation platform developed to explore fundamental concepts in CubeSat systems engineering.

The project models selected satellite subsystems, including the Onboard Computer (OBC), Electrical Power System (EPS), sensors, telemetry communication, ground station operations, command handling, fault injection, and mission verification.

It uses configurable mission parameters, simulated subsystem behaviour, communication fault models, and automated tests to evaluate system behaviour under normal and abnormal operating conditions.

> **Project scope:** CubeSat-X is a software-only engineering simulation. It does not use physical satellite hardware, perform actual RF transmission, or represent flight-qualified satellite software.

## Project Screenshots

The following screenshots demonstrate the main simulation and verification features.

### 1. Mission Simulation

![CubeSat-X Mission Simulation](screenshots/mission-simulation.png)

### 2. Ground Station Dashboard

![Ground Station Dashboard](screenshots/ground-station-dashboard.png)

### 3. RF Link Budget Analysis

![RF Link Budget Calculation](screenshots/rf-link-budget.png)

### 4. Automated Test Execution

![Automated Test Execution](screenshots/test-execution.png)

### 5. Verification Test Results

![Verification Test Results](screenshots/test-results.png)

## Verification Snapshot

| Metric | Result |
|---|---|
| Automated tests | 41 passed |
| Test framework | Pytest |
| Programming language | Python |
| Simulated RF scenario | 437 MHz |
| Illustrative satellite-ground distance | 500 km |
| Calculated theoretical link margin | 12.77 dB |

*The RF result is a theoretical calculation based on illustrative assumptions, not a measured radio link.*

## Engineering Objectives

- Model a simplified CubeSat onboard computer.
- Simulate satellite sensor measurements and operating conditions.
- Implement basic electrical power monitoring.
- Develop battery and thermal safety protection.
- Generate telemetry packets and validate CRC32 checksums.
- Simulate communication latency, packet loss, and corruption.
- Develop a ground station telemetry receiver and dashboard.
- Implement satellite command handling.
- Inject abnormal operating conditions and evaluate recovery.
- Calculate theoretical RF link-budget parameters.
- Validate mission configuration before subsystem initialization.
- Record timestamped mission events.
- Verify system behaviour through automated Python tests.

## System Architecture

```text
                    CUBESAT-X
                        |
           +------------+------------+
           |                         |
    Satellite Subsystems       Mission Configuration
           |                         |
     +-----+------+             Configuration
     |            |               Validator
    OBC           EPS                  |
     |            |                   |
     +------+-----+-------------------+
            |
       Sensor Data
            |
      Telemetry Generation
            |
     CRC32 Packet Validation
            |
   Simulated Communication Channel
            |
       Ground Station
            |
     +-----+------+
     |            |
  Dashboard   Command Console
     |            |
     +------+-----+
            |
      Mission Logging
            |
     Automated Verification
```

## Technology Stack

| Technology | Application |
|---|---|
| Python 3 | Main programming language |
| JSON | Mission configuration and telemetry serialization |
| Pytest | Automated software verification |
| CRC32 | Telemetry packet integrity checking |
| Python Standard Library | Logging, file operations, configuration handling and simulation |
| PowerShell | Development and execution environment |

## Implemented Engineering Features

### 1. Onboard Computer (OBC)

- Simulated onboard computer operations.
- Telemetry collection and operating-condition monitoring.
- Configurable thermal protection.
- Latched safe-mode activation during critical conditions.
- Explicit safe-mode recovery after safety conditions are restored.

### 2. Sensors and Electrical Power System (EPS)

- Simulated internal temperature measurements.
- Battery voltage and percentage monitoring.
- Configurable battery thresholds.
- Power-status evaluation.
- Safe-mode protection during critical battery conditions.

### 3. Telemetry and Communication

- JSON telemetry packet generation.
- CRC32 checksum calculation and validation.
- Configurable communication latency.
- Probabilistic packet loss.
- Simulated packet corruption.

### 4. Ground Station

- Telemetry packet reception and validation.
- Terminal-based telemetry dashboard.
- Satellite command console.
- Display of satellite operating conditions.

### 5. Command Handling

| Command | Function |
|---|---|
| `REQUEST_TELEMETRY` | Requests satellite telemetry |
| `ENTER_SAFE_MODE` | Activates safe mode |
| `EXIT_SAFE_MODE` | Requests recovery to normal mode |

The satellite rejects safe-mode exit requests while critical battery or temperature conditions remain active.

### 6. Fault Injection and Recovery

Simulates abnormal operating conditions, including:

- Critically low battery.
- High internal temperature.
- Communication failure.
- Communication recovery.

The communication recovery mechanism restores the originally configured packet-loss probability.

### 7. RF Link Budget Analysis

Implements a theoretical RF link-budget model using:

- Operating frequency.
- Satellite-ground distance.
- Transmitter power.
- Transmitting and receiving antenna gains.
- System losses.
- Free-space path loss (FSPL).
- Received signal power.
- Receiver sensitivity.
- Link margin.

The current illustrative scenario uses a 437 MHz frequency and a 500 km satellite-ground distance.

The calculated link margin is **12.77 dB** under the configured assumptions. This indicates theoretical feasibility within the simplified model, not actual RF performance.

### 8. Mission Configuration Validation

Validates:

- Required configuration sections and fields.
- Nested configuration parameters.
- Data types and valid parameter ranges.
- Simulation cycle count.
- Communication latency and error probabilities.
- Battery percentages, thresholds, and voltage.
- Temperature parameters.

Invalid configurations are rejected before satellite subsystem initialization.

### 9. Mission Event Logging

Records timestamped events, including:

- Mission startup.
- Successful telemetry reception.
- Telemetry reception failures.
- Mission completion.

## Project Structure

```text
CubeSat-X/
|
|-- satellite/
|   |-- onboard_computer.py
|   |-- sensors.py
|   |-- power_system.py
|
|-- communication/
|   |-- telemetry.py
|   |-- command_handler.py
|   |-- communication_channel.py
|
|-- ground_station/
|   |-- ground_station.py
|   |-- dashboard.py
|   |-- command_console.py
|
|-- simulation/
|   |-- satellite_simulator.py
|   |-- mission_scenario.py
|   |-- fault_injector.py
|   |-- rf_link_budget.py
|   |-- config_validator.py
|
|-- verification/
|   |-- requirements.py
|   |-- test_satellite.py
|   |-- test_communication.py
|   |-- test_config_validator.py
|   |-- test_rf_link_budget.py
|   |-- test_fault_injection.py
|   |-- test_mission_logger.py
|   |-- test_command_handler.py
|
|-- documentation/
|   |-- system_requirements.md
|   |-- system_architecture.md
|   |-- interface_control_document.md
|   |-- verification_test_report.md
|
|-- data/
|   |-- mission_config.json
|
|-- screenshots/
|   |-- mission-simulation.png
|   |-- ground-station-dashboard.png
|   |-- rf-link-budget.png
|   |-- test-execution.png
|   |-- test-results.png
|
|-- main.py
|-- README.md
|-- requirements.txt
|-- test_dashboard.py
|-- test_command_console.py
```

## Installation and Execution

### Prerequisites

- Python 3.10 or later.
- Git.
- Visual Studio Code (recommended).

### 1. Clone the Repository

```powershell
git clone https://github.com/Praveenpspk12/CubeSat-X.git
cd CubeSat-X
```

### 2. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Run the Mission Simulation

```powershell
python main.py
```

### 4. Run All Verification Tests

```powershell
python -m pytest -v -p no:cacheprovider
```

### 5. Run Subsystem Verification Tests

```powershell
python -m pytest verification -v -p no:cacheprovider
```

## Verification Results

The current automated verification suite contains **41 tests across nine categories**.

| Test Category | Passed |
|---|---:|
| Satellite Operations | 11 |
| Command Handler | 8 |
| Configuration Validator | 7 |
| RF Link Budget | 4 |
| Communication | 3 |
| Fault Injection | 2 |
| Ground Station Dashboard | 2 |
| Command Console | 3 |
| Mission Logging | 1 |
| **Total** | **41** |

Latest recorded local execution:

```text
41 passed in 0.27s
```

Environment used for this reported run:

- Python 3.15.2
- Pytest 9.2.0

These results demonstrate software-level verification only. They do not constitute hardware validation, environmental qualification, or flight certification.

## Engineering Documentation

Detailed engineering documents are available in the `documentation/` directory:

- [System Requirements](documentation/system_requirements.md)
- [System Architecture](documentation/system_architecture.md)
- [Interface Control Document](documentation/interface_control_document.md)
- [Verification Test Report](documentation/verification_test_report.md)

## Current Limitations

CubeSat-X is an educational software simulation with the following limitations:

- No physical satellite hardware integration.
- No actual RF transmission or reception.
- No real UART, SPI, I2C, CAN, or RS-422 hardware interfaces.
- No flight-qualified firmware or real-time operating system.
- No hardware-in-the-loop testing.
- RF calculations use simplified illustrative assumptions.
- Communication behaviour is probabilistic and simulated.
- Sensor readings are generated in software.
- No orbital dynamics or attitude-control hardware simulation.

## Future Improvements

- Expand subsystem modelling and requirements traceability.
- Improve verification coverage of subsystem interfaces.
- Introduce more detailed power-budget analysis.
- Add orbital dynamics and attitude simulation.
- Improve telemetry visualization and fault diagnostics.
- Extend command acknowledgement and recovery mechanisms.
- Explore embedded C/C++ firmware implementation.
- Investigate hardware-in-the-loop testing when equipment becomes available.

## Project Purpose

CubeSat-X was developed as a practical learning exercise in satellite systems engineering, avionics architecture, telemetry, communication concepts, fault handling, mission simulation, and verification.

The goal is to apply software engineering and verification practices to selected satellite subsystem behaviours while developing a stronger understanding of spacecraft systems engineering.

## Repository

**GitHub:** https://github.com/Praveenpspk12/CubeSat-X