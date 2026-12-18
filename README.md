# CubeSat-X
### Software-Defined Satellite Avionics & Mission Simulation Platform

[![Python](https://img.shields.io/badge/Python-3.15-blue?logo=python)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/Tests-41%20Passed-success)](#verification-and-testing)
[![Platform](https://img.shields.io/badge/Platform-Software%20Simulation-informational)](#project-overview)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**CubeSat-X is a Python-based satellite avionics and mission simulation platform designed to model essential spacecraft operations, monitor simulated telemetry, evaluate communication reliability, inject system faults, and demonstrate mission-control workflows.**

The project brings together onboard computer simulation, electrical power monitoring, telemetry communication, fault management, RF link-budget analysis, and a visual ground-station dashboard.

> This is a software-only engineering simulation. It does not interface with real satellite hardware, transmit RF signals, or provide flight-qualified spacecraft software.

---

## Project Overview

Small satellites rely on coordinated subsystems to maintain spacecraft health, manage power, communicate telemetry, and respond to unexpected operating conditions.

CubeSat-X explores these engineering concepts through a modular software architecture.

The platform simulates spacecraft behaviour and provides a ground-station interface for observing mission activity, monitoring system parameters, executing commands, and evaluating simulated failures.


## Mission Control Dashboard

CubeSat-X includes an interactive mission-control dashboard built with Streamlit. It provides a centralized interface for monitoring simulated spacecraft operations, analyzing telemetry, testing communication behaviour, and evaluating system faults.

### Ground Station Dashboard
![Ground Station Dashboard](screenshots/ground-station-dashboard.png)

### Mission Simulation
![Mission Simulation](screenshots/mission-simulation.png)

### RF Link Budget Analysis
![RF Link Budget](screenshots/rf-link-budget.png)

### Automated Test Execution
![Test Execution](screenshots/test-execution.png)


### Updated Mission Control Dashboard

#### Mission Overview
![Mission Overview](screenshots/mission-overview-new.png)

#### Telemetry Monitoring
![Telemetry Dashboard](screenshots/telemetry-new.png)

#### Fault Management and Safe Mode
![Fault Management](screenshots/fault-management-new.png)


### Verification Results
![Test Results](screenshots/test-results.png)

**Screenshots**

Add your actual dashboard screenshots to the `screenshots/` directory and display them here:

```text
screenshots/
├── mission-overview.png
├── telemetry-dashboard.png
├── communication-dashboard.png
├── fault-management.png
├── rf-link-budget.png
└── verification-dashboard.png
```

Example:

```markdown
![Mission Overview](screenshots/mission-overview.png)
```

---

## System Architecture

CubeSat-X follows a modular architecture in which individual software components represent different spacecraft and ground-segment responsibilities.

```text
                  CUBESAT-X
                      |
          +-----------+-----------+
          |                       |
    SPACECRAFT SYSTEMS       GROUND SEGMENT
          |                       |
    +-----+------+          +-----+------+
    |            |          |            |
   OBC          EPS     Ground Station  Command
    |            |          |           Console
 Sensors     Power Mgmt     |
    |            |          |
    +------+-----+          |
           |                |
       Telemetry             |
           |                |
    Communication Channel ---+
           |
    Fault Management
           |
    Mission Simulation
           |
    RF Link Analysis
           |
    Verification & Testing
```

### Core Components

| Component | Responsibility |
|---|---|
| Onboard Computer | Simulates spacecraft control and health monitoring |
| Sensors | Provides simulated temperature and system measurements |
| Power System | Monitors simulated battery and power conditions |
| Telemetry | Generates structured JSON telemetry packets |
| Communication | Models packet delivery, latency, loss and corruption |
| Command Handler | Processes spacecraft commands |
| Fault Injector | Simulates abnormal operating conditions |
| Safe Mode | Demonstrates protective spacecraft operating behaviour |
| RF Link Budget | Calculates theoretical communication link parameters |
| Ground Station | Displays telemetry and supports command interaction |

---

## Key Features

### 1. Onboard Computer Simulation
- Simulated spacecraft health monitoring.
- Temperature and battery monitoring.
- Safe-mode activation and recovery.
- Mission-state management.

### 2. Telemetry and Communication
- Structured JSON telemetry packets.
- CRC32-based packet integrity checking.
- Simulated communication latency.
- Packet loss and corruption modelling.
- Communication performance tracking.

### 3. Fault Detection and Recovery
- Low-battery fault injection.
- High-temperature fault injection.
- Communication failure simulation.
- Safe-mode response and recovery workflows.

### 4. Ground Station
- Telemetry monitoring.
- Spacecraft command execution.
- Mission event tracking.
- Communication statistics.
- Visual mission-control dashboard.

### 5. RF Link-Budget Analysis
- Theoretical RF link calculations.
- Configurable communication parameters.
- Frequency and orbital-distance modelling.
- Link-budget evaluation.

### 6. Mission Verification
- Automated test execution.
- Component-level verification.
- Communication and telemetry tests.
- Fault-injection tests.
- Configuration validation tests.

---

## Technology Stack

| Technology | Usage |
|---|---|
| Python | Simulation and application logic |
| Streamlit | Interactive mission-control dashboard |
| JSON | Mission configuration and telemetry data |
| CSV | Telemetry data logging |
| CRC32 | Packet integrity verification |
| Pytest | Automated software testing |
| Git & GitHub | Version control and project management |

---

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
│   ├── test_rf_link_budget.py
│   ├── test_fault_injection.py
│   ├── test_mission_logger.py
│   ├── test_command_handler.py
│   └── test_config_validator.py
│
├── data/
│   └── mission_config.json
│
├── visual_dashboard/
│   ├── app.py
│   └── simulation_controller.py
│
├── screenshots/
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Getting Started

### Prerequisites

- Python 3.10 or later.
- Git.
- Windows, Linux, or macOS.

### 1. Clone the repository

```bash
git clone https://github.com/Praveenpspk12/CubeSat-X.git
cd CubeSat-X
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch the mission-control dashboard

```bash
python -m streamlit run visual_dashboard/app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

### 6. Run automated tests

```bash
python -m pytest -v -p no:cacheprovider
```

---

## Verification and Testing

The project currently has **41 passing automated tests**.

| Verification Area | Coverage |
|---|---|
| Satellite systems | Component behaviour |
| Telemetry | Packet generation and integrity |
| Communication | Packet delivery and failure scenarios |
| RF link budget | Theoretical link calculations |
| Fault injection | Simulated fault responses |
| Mission logging | Event recording |
| Command handling | Command processing |
| Configuration | Mission configuration validation |

**Latest recorded test result:**

```text
41 passed in 0.24s
```

This result represents the latest completed local test run and may change as the project evolves.

---

## Engineering Concepts Demonstrated

CubeSat-X provides practical exposure to:

- Embedded-system concepts through onboard computer simulation.
- Satellite subsystem architecture.
- Telemetry generation and data integrity.
- Communication-channel reliability modelling.
- Fault management and safe-mode concepts.
- RF communication link-budget fundamentals.
- Ground-station monitoring and command workflows.
- Modular software design and automated verification.

---

## Project Limitations

CubeSat-X is an educational and engineering software simulation.

It currently does not include:

- Physical CubeSat hardware integration.
- Real sensor interfaces.
- Actual RF transmission or reception.
- Live orbital tracking.
- Hardware-in-the-loop testing.
- Flight-qualified software or certification.

All spacecraft measurements and mission events are generated within the simulation environment.

---

## Future Development

Potential future improvements include:

- More detailed orbital and attitude simulation.
- Additional spacecraft subsystem models.
- Advanced telemetry visualizations.
- More realistic communication-channel modelling.
- Extended fault-detection and recovery scenarios.
- Hardware-in-the-loop integration.
- Expanded verification and system-level testing.

---

## Author

**Praveen**

B.Tech – Electronics and Communication Engineering

Interests: Satellite Systems, Embedded Systems, Aerospace Software, Python Development, and Space Technology.

GitHub: [Praveenpspk12](https://github.com/Praveenpspk12)

---

## License

This project is intended for educational and engineering demonstration purposes.

See the repository's license file for applicable usage terms.
