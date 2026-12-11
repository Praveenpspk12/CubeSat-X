# CubeSat-X — System Architecture Document

## 1. Introduction

CubeSat-X is a software-defined satellite avionics and mission simulation platform developed using Python.

The project models selected satellite onboard operations, telemetry handling, communication behaviour, ground-station interaction, fault conditions, and basic RF link-budget calculations.

The architecture is divided into five major subsystems:

1. Satellite subsystem
2. Communication subsystem
3. Ground station subsystem
4. Mission simulation subsystem
5. Verification subsystem

## 2. High-Level Architecture

```text
                  CUBESAT-X MISSION SIMULATION

+------------------------------------------------+
|              SATELLITE SUBSYSTEM               |
|                                                |
|  +------------------+  +--------------------+  |
|  | Onboard Computer |  | Sensor Simulation  |  |
|  | (OBC)            |  |                    |  |
|  +------------------+  +--------------------+  |
|           |                    |               |
|           +----------+---------+               |
|                      |                         |
|               +--------------+                 |
|               | Power System |                 |
|               +--------------+                 |
|                                                |
|       Battery and Thermal Safe-Mode Logic      |
+------------------------+-----------------------+
                         |
                         | Telemetry Data
                         v
+------------------------------------------------+
|            COMMUNICATION SUBSYSTEM             |
|                                                |
|  +------------------+  +--------------------+  |
|  | Telemetry Packet |  | Communication      |  |
|  | JSON / CRC32     |  | Channel            |  |
|  +------------------+  +--------------------+  |
|                                                |
|             Command Handler                    |
+------------------------+-----------------------+
                         |
                         | Simulated Transmission
                         v
+------------------------------------------------+
|             GROUND STATION SUBSYSTEM           |
|                                                |
|  +------------------+  +--------------------+  |
|  | Packet Validation|  | Telemetry Dashboard|  |
|  +------------------+  +--------------------+  |
|                                                |
|               Command Console                  |
+------------------------------------------------+

+------------------------------------------------+
|          MISSION SIMULATION SUBSYSTEM          |
|                                                |
|  Satellite Simulator                           |
|  Mission Configuration Validator               |
|  RF Link-Budget Analysis                       |
|  Fault Injection and Recovery                  |
|  Mission Event Logging                         |
+------------------------------------------------+

+------------------------------------------------+
|             VERIFICATION SUBSYSTEM             |
|                                                |
|  Pytest Automated Test Suite                   |
|  Requirements-Based Verification              |
|  Subsystem and Interface Testing               |
+------------------------------------------------+
```

## 3. Subsystem Responsibilities

### 3.1 Satellite Subsystem

The satellite subsystem represents the spacecraft's simulated onboard electronics.

Components:

- **Onboard Computer:** Coordinates simulated onboard operations and generates telemetry.
- **Sensors:** Generate temperature, battery voltage, and battery percentage readings.
- **Power System:** Evaluates battery condition and identifies normal, low, and critical battery states.
- **Safe-Mode Management:** Activates and latches safe mode when critical battery or thermal conditions occur. Recovery is permitted only after the relevant safety conditions are healthy and an explicit recovery operation is requested.

### 3.2 Communication Subsystem

The communication subsystem represents the simulated data exchange path between the satellite and ground station.

Components:

- **Telemetry Packet:** Serializes telemetry information into JSON.
- **CRC32:** Generates and validates telemetry packet checksums.
- **Communication Channel:** Simulates configurable transmission latency, packet loss, and data corruption.
- **Command Handler:** Processes supported commands and returns execution responses.

### 3.3 Ground Station Subsystem

The ground station receives telemetry packets and presents validated satellite information.

Components:

- **Ground Station Receiver:** Validates incoming telemetry packets before accepting them.
- **Telemetry Dashboard:** Displays satellite identity, temperature, battery voltage, battery percentage, power status, and operating mode.
- **Command Console:** Provides a text-based interface for sending commands and displaying satellite responses.

### 3.4 Mission Simulation Subsystem

This subsystem coordinates mission execution and engineering analysis.

Components:

- **Satellite Simulator:** Integrates satellite operations, communication, and ground-station interaction.
- **Mission Configuration Validator:** Checks required configuration fields, data types, and parameter ranges before subsystem initialization.
- **RF Link Budget:** Estimates theoretical free-space path loss, received signal power, and link margin.
- **Fault Injector:** Simulates abnormal battery, temperature, and communication conditions.
- **Mission Logger:** Records important mission events, including startup, telemetry reception, communication failures, and mission completion.

### 3.5 Verification Subsystem

The verification subsystem uses Pytest to evaluate software behaviour against the project's illustrative requirements.

Current automated verification covers:

- Satellite telemetry generation
- Battery status and protection
- Thermal protection
- Safe-mode latching and recovery
- Command processing and rejection of unknown commands
- Telemetry serialization and checksum validation
- Communication packet loss and corruption
- Communication fault recovery
- Mission configuration validation
- RF link-budget calculations
- Mission event logging
- Dashboard output
- Command-console behaviour

The current automated test suite contains 41 passing tests.

## 4. Telemetry Data Flow

1. Sensors generate simulated readings.
2. The onboard computer collects the readings.
3. The power system evaluates battery condition.
4. Thermal protection evaluates the simulated temperature.
5. The onboard computer determines the operating mode.
6. Telemetry information is serialized into JSON.
7. A CRC32 checksum is generated.
8. The communication channel simulates transmission.
9. The ground station validates the received packet.
10. Valid telemetry is displayed on the dashboard.
11. Mission events are recorded in the event log.

If a packet is lost or corrupted, the communication and validation logic handles the failed transmission rather than treating it as valid telemetry.

## 5. Command Data Flow

1. A ground-station operator submits a command through the command console.
2. The command console forwards it to the command handler.
3. The command handler validates and identifies the requested command.
4. The onboard computer executes the operation when permitted.
5. For safe-mode recovery, the onboard computer checks the battery and temperature conditions.
6. A success, rejection, or error response is returned to the command console.

Supported commands currently include:

| Command | Function |
|---|---|
| `REQUEST_TELEMETRY` | Collects and returns satellite telemetry. |
| `ENTER_SAFE_MODE` | Requests entry into safe mode. |
| `EXIT_SAFE_MODE` | Requests safe-mode recovery, subject to safety checks. |

Unknown commands are rejected.

## 6. Mission Configuration Flow

1. The satellite simulator loads the mission configuration from `data/mission_config.json`.
2. The configuration validator checks required fields and data types.
3. Configurable communication, battery, and temperature parameters are checked against their permitted ranges.
4. Invalid configuration causes validation to fail before satellite subsystem initialization.
5. Valid configuration values are used to initialize the simulated mission.

This provides a basic configuration-control mechanism for repeatable simulation scenarios.

## 7. Engineering Assumptions

- Satellite operations are represented through software simulation.
- Sensor readings are generated using simulated values and random variations.
- Battery and temperature thresholds are illustrative.
- Communication behaviour is probabilistic.
- CRC32 is used for simulated packet-integrity checking, not as a substitute for a complete spacecraft communications protocol.
- RF calculations use a simplified free-space propagation model.
- No real RF hardware or satellite communication link is involved.
- The architecture does not represent flight-qualified firmware or a complete spacecraft avionics design.

## 8. Future Architecture Improvements

- Introduce orbital mechanics and satellite visibility modelling.
- Add explicit communication interface models such as UART, SPI, I2C, CAN, and RS-422.
- Develop a graphical ground-station interface.
- Introduce more detailed subsystem interfaces and data contracts.
- Extend fault recovery and safe-mode verification scenarios.
- Add telemetry sequence numbers and additional packet-integrity checks.
- Improve requirements traceability and verification coverage.
- Add hardware-in-the-loop testing capabilities when suitable equipment becomes available.