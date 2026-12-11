# CubeSat-X: Software-Defined Satellite Avionics & Mission Simulation Platform

## Project Overview

CubeSat-X is a Python-based software simulation platform developed to demonstrate fundamental concepts of CubeSat avionics, onboard computer operations, electrical power management, telemetry communication, ground station monitoring, command handling, fault injection, and mission verification.

The project models a simplified satellite mission using configurable mission parameters, simulated subsystem behaviour, communication faults, and automated verification tests.

**Important:** CubeSat-X is a software-only engineering simulation. It does not use physical satellite hardware, perform real RF transmission, or represent flight-qualified satellite software.

## Objectives

- Simulate a CubeSat onboard computer (OBC).
- Model basic satellite sensor measurements.
- Simulate an Electrical Power System (EPS).
- Implement battery monitoring and safe-mode protection.
- Generate and validate telemetry packets using CRC32 checksums.
- Simulate communication latency, packet loss, and packet corruption.
- Implement a ground station telemetry receiver and dashboard.
- Support ground station command handling.
- Simulate abnormal mission conditions through fault injection.
- Calculate theoretical RF link-budget parameters.
- Validate mission configuration before subsystem initialization.
- Record mission events using timestamped logs.
- Verify system behaviour using automated Python tests.

## System Architecture

```text
                  CUBESAT-X
                      |
          +-----------+-----------+
          |                       |
    Satellite Subsystems     Mission Configuration
          |                       |
    +-----+------+           Configuration
    |            |             Validator
   OBC          EPS                 |
    |            |                  |
    +------+-----+------------------+
           |
      Sensor Data
           |
      Telemetry
           |
   CRC32 Packet Generation
           |
   Simulated Communication
           |
      Ground Station
           |
    +------+------+
    |             |
 Dashboard    Command Console
    |             |
    +------+------+
           |
     Mission Logging
           |
    Verification Tests
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| JSON | Mission configuration and telemetry serialization |
| Pytest | Automated verification |
| CRC32 | Telemetry packet integrity checking |
| PowerShell | Development and execution environment |

The project also uses Python standard-library modules for configuration handling, logging, random simulation behaviour, and file operations.

## Project Structure

```text
CubeSat-X/
│
├── satellite/
│   ├── onboard_computer.py
│   ├── sensors.py
│   └── power_system.py
│
├── communication/
│   ├── telemetry.py
│   ├── command_handler.py
│   └── communication_channel.py
│
├── ground_station/
│   ├── ground_station.py
│   ├── dashboard.py
│   └── command_console.py
│
├── simulation/
│   ├── satellite_simulator.py
│   ├── mission_scenario.py
│   ├── fault_injector.py
│   ├── rf_link_budget.py
│   └── config_validator.py
│
├── verification/
│   ├── requirements.py
│   ├── test_satellite.py
│   ├── test_communication.py
│   ├── test_config_validator.py
│   ├── test_rf_link_budget.py
│   ├── test_fault_injection.py
│   ├── test_mission_logger.py
│   └── test_command_handler.py
│
├── documentation/
│   ├── system_requirements.md
│   ├── system_architecture.md
│   ├── interface_control_document.md
│   └── verification_test_report.md
│
├── data/
│   ├── mission_config.json
│   ├── telemetry_log.csv
│   └── mission_events.log
│
├── main.py
├── README.md
├── test_dashboard.py
└── test_command_console.py
```

## Implemented Features

### 1. Onboard Computer (OBC)

- Simulated onboard computer operations.
- Collection of satellite telemetry.
- Monitoring of satellite operating conditions.
- Configurable thermal protection.
- Latched safe-mode activation under critical conditions.
- Explicit safe-mode recovery after safety conditions are restored.

### 2. Satellite Sensors

Simulates measurements for:

- Internal temperature.
- Battery voltage.
- Battery percentage.

Sensor readings include controlled random variations to represent changing operating conditions.

### 3. Electrical Power System (EPS)

- Battery percentage monitoring.
- Configurable low-battery threshold.
- Configurable critical-battery threshold.
- Power-status evaluation.
- Safe-mode protection during critical battery conditions.

### 4. Telemetry and Communication

- JSON telemetry packet generation.
- CRC32 checksum calculation.
- Packet integrity verification.
- Configurable simulated communication latency.
- Random packet loss.
- Simulated packet corruption.

### 5. Ground Station

- Telemetry packet reception.
- Packet integrity validation.
- Terminal-based telemetry dashboard.
- Satellite command console.
- Display of satellite operating conditions.

### 6. Command Handling

Supported commands:

| Command | Description |
|---|---|
| REQUEST_TELEMETRY | Requests satellite telemetry |
| ENTER_SAFE_MODE | Activates safe mode |
| EXIT_SAFE_MODE | Requests return to normal mode |

The satellite rejects an exit-safe-mode command when critical battery or high-temperature safety conditions remain active.

Safe mode remains latched after a fault until recovery is explicitly requested and the safety checks pass.

### 7. Fault Injection

Simulates abnormal operating conditions:

- Critically low battery.
- High internal temperature.
- Communication failure.
- Communication recovery.

The communication recovery mechanism restores the original configured packet-loss probability.

### 8. RF Link Budget Analysis

Implements a theoretical RF link-budget calculation using:

- Operating frequency.
- Satellite-ground distance.
- Transmitter power.
- Transmitting antenna gain.
- Receiving antenna gain.
- System losses.
- Receiver sensitivity.
- Free-space path loss (FSPL).
- Received signal power.
- Link margin.

The current model uses illustrative assumptions for a simulated 437 MHz communication scenario over a 500 km distance.

A positive calculated link margin indicates theoretical feasibility under those assumptions. It does not establish real-world RF performance or validate an actual radio link.

### 9. Mission Configuration Validation

The configuration validator checks:

- Required mission configuration sections.
- Required nested configuration fields.
- Configuration data types.
- Positive simulation cycle count.
- Communication latency.
- Packet-loss and corruption probabilities.
- Battery percentages and thresholds.
- Battery voltage.
- Temperature parameters.

Invalid configurations are rejected before satellite subsystem initialization.

### 10. Mission Event Logging

Records timestamped mission events, including:

- Mission startup.
- Successful telemetry reception.
- Telemetry reception failures.
- Mission completion.

Events are stored in the mission event log.

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Visual Studio Code (recommended).
- Windows, Linux, or macOS.

### Install Dependencies

```powershell
python -m pip install pytest
```

### Run the Mission Simulation

From the project root directory:

```powershell
python main.py
```

### Run All Automated Verification Tests

```powershell
python -m pytest -v -p no:cacheprovider
```

To run only the subsystem verification tests:

```powershell
python -m pytest verification -v -p no:cacheprovider
```

## Verification Results

The current automated verification suite contains **41 tests** across nine test categories.

| Test Category | Tests Passed |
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

Latest recorded full-suite result:

```text
41 passed in 0.27s
```

All 41 tests passed in the reported local execution on Python 3.15.2 and pytest 9.2.0.

These results represent software-level verification only. They do not constitute hardware validation, environmental qualification, or flight certification.

## Engineering Documentation

Additional technical documentation is available in the `documentation/` directory:

- System Requirements Specification.
- System Architecture.
- Interface Control Document (ICD).
- Verification Test Report.

## Current Limitations

CubeSat-X is an educational software simulation and has the following limitations:

- No physical satellite hardware integration.
- No actual RF transmission or reception.
- No real UART, SPI, I2C, CAN, or RS-422 hardware interfaces.
- No real-time operating system or flight-qualified firmware.
- No hardware-in-the-loop testing.
- RF calculations use illustrative assumptions.
- Communication behaviour is probabilistic and simulated.
- Sensor readings are generated in software.
- No orbital dynamics or attitude-control hardware simulation.

## Future Improvements

- Implement more detailed satellite subsystem models.
- Expand requirements-to-test traceability.
- Improve verification coverage for subsystem interfaces.
- Add orbital dynamics and attitude simulation.
- Develop more detailed power-budget analysis.
- Improve telemetry visualization.
- Introduce more detailed command acknowledgement and fault recovery.
- Explore embedded C/C++ firmware concepts.
- Investigate hardware-in-the-loop testing when equipment becomes available.

## Project Purpose

CubeSat-X was developed as a practical learning exercise in satellite systems engineering, avionics architecture, telemetry, communication concepts, fault handling, mission simulation, and verification.

It demonstrates how software engineering methods can be applied to model and test selected satellite subsystem behaviours without requiring physical hardware.