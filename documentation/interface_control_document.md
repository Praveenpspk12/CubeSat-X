# CubeSat-X — Interface Control Document (ICD)

## 1. Purpose

This document defines the logical interfaces and data exchange between the simulated satellite, communication subsystem, mission simulation, and ground station.

The interfaces described here are software-level interfaces for the CubeSat-X simulation. They do not represent validated physical electrical interfaces.

## 2. Interface Overview

| Interface ID | Source | Destination | Data |
|---|---|---|---|
| ICD-001 | Sensors | Onboard Computer | Temperature, battery voltage, and battery percentage |
| ICD-002 | Onboard Computer | Telemetry Packet | Telemetry dictionary |
| ICD-003 | Telemetry Packet | Communication Channel | JSON payload and CRC32 checksum |
| ICD-004 | Communication Channel | Ground Station | Transmitted packet or transmission failure |
| ICD-005 | Ground Station | Dashboard | Validated telemetry dictionary |
| ICD-006 | Command Console | Command Handler | Command string |
| ICD-007 | Command Handler | Onboard Computer | Command execution request |
| ICD-008 | Mission Simulator | Mission Logger | Mission event details |
| ICD-009 | Mission Configuration | Configuration Validator | Mission parameters and configuration values |
| ICD-010 | Fault Injector | Satellite / Communication Channel | Simulated fault conditions and recovery operations |

## 3. Telemetry Interface

### 3.1 Data Format

Telemetry is serialized using JSON.

Example:

```json
{
  "satellite_id": "SAT-001",
  "temperature": 25.2,
  "battery_voltage": 8.2,
  "battery_percentage": 95.5,
  "power_status": "NORMAL",
  "operating_mode": "NORMAL"
}
```

The values above are illustrative example data and do not represent measured spacecraft telemetry.

### 3.2 Telemetry Field Definitions

| Field | Data Type | Description |
|---|---|---|
| satellite_id | String | Simulated satellite identifier |
| temperature | Number | Simulated internal temperature in degrees Celsius |
| battery_voltage | Number | Simulated battery voltage in volts |
| battery_percentage | Number | Estimated battery charge percentage |
| power_status | String | Battery condition: NORMAL, LOW, or CRITICAL |
| operating_mode | String | Simulated operating mode: NORMAL or SAFE_MODE |

### 3.3 Telemetry Packet Structure

The simulated telemetry packet contains:

| Field | Data Type | Description |
|---|---|---|
| payload | String | JSON-serialized telemetry |
| checksum | Integer | CRC32 checksum of the serialized payload |

### 3.4 Packet Validation

The receiving ground station calculates the CRC32 checksum again and compares it with the received checksum.

- If both checksum values match, the packet passes the integrity check.
- If the values do not match, the packet is rejected.
- If the communication channel drops a packet, no valid packet is delivered to the receiver.

CRC32 is used for basic accidental corruption detection. It does not provide encryption, authentication, or protection against intentional packet modification.

## 4. Command Interface

### 4.1 Supported Commands

The command handler currently supports the following commands:

| Command | Purpose |
|---|---|
| `REQUEST_TELEMETRY` | Collects and returns a new telemetry reading. |
| `ENTER_SAFE_MODE` | Places the simulated satellite in safe mode. |
| `EXIT_SAFE_MODE` | Requests a return to normal operating mode, subject to safety checks. |

Commands are normalized to uppercase and surrounding whitespace is removed before processing.

### 4.2 Command Response Structure

Command responses use a Python dictionary containing:

| Field | Data Type | Description |
|---|---|---|
| status | String | Execution result, such as SUCCESS, ERROR, or REJECTED |
| message | String | Description of the command result |
| data | Dictionary (when applicable) | Returned telemetry information |

Example successful telemetry response:

```json
{
  "status": "SUCCESS",
  "message": "Telemetry collected",
  "data": {
    "satellite_id": "SAT-001",
    "temperature": 25.2,
    "battery_voltage": 8.2,
    "battery_percentage": 95.5,
    "power_status": "NORMAL",
    "operating_mode": "NORMAL"
  }
}
```

The response above is illustrative.

### 4.3 Safe-Mode Command Behaviour

- `ENTER_SAFE_MODE` activates safe mode.
- `EXIT_SAFE_MODE` requests recovery.
- Recovery is rejected if the battery remains critically low or is not above the configured low-battery threshold.
- Recovery is also rejected if temperature remains at or above the configured maximum safe temperature.
- Recovery is permitted after the relevant conditions become healthy.

Safe mode remains latched until an explicit successful recovery operation clears it.

## 5. Communication Channel Parameters

The communication channel supports configurable simulation parameters.

| Parameter | Default Value | Purpose |
|---|---:|---|
| latency | 0 seconds in mission configuration | Simulated transmission delay |
| packet_loss_probability | 0.05 | Probability of packet loss |
| corruption_probability | 0.02 | Probability of packet corruption |

These values are software simulation settings, not measured RF-channel characteristics.

Packet loss and corruption are modelled probabilistically. The fault-injection subsystem can temporarily simulate complete communication failure and restore the original configured packet-loss probability.

## 6. Ground Station Interface

The ground station performs the following operations:

1. Receives a simulated telemetry packet.
2. Checks whether a packet was received.
3. Validates its checksum.
4. Rejects invalid or corrupted packets.
5. Passes valid telemetry to the dashboard.
6. Displays the available satellite health parameters.

The dashboard supports optional telemetry fields by displaying a fallback value when a field is unavailable.

## 7. Mission Configuration Interface

Mission parameters are supplied through:

`data/mission_config.json`

The configuration includes:

- Satellite identification and mission name.
- Number of simulation cycles.
- Communication latency and error probabilities.
- Initial battery percentage and voltage.
- Low and critical battery thresholds.
- Initial temperature and maximum safe temperature.

The mission configuration validator checks required fields, section data types, and parameter ranges before satellite subsystem initialization.

Invalid configuration values cause validation to fail rather than being accepted as valid mission settings.

## 8. Physical Interface Considerations

The current implementation does not communicate through physical UART, SPI, I2C, CAN, or RS-422 interfaces.

These protocols are identified as future engineering extensions.

A real spacecraft ICD would additionally define:

- Electrical characteristics and voltage levels.
- Connector and pin assignments.
- Signal direction and timing.
- Data rates and communication protocols.
- Message identifiers and packet formats.
- Interface tolerances and fault-handling behaviour.
- Electrical isolation and grounding requirements where applicable.

## 9. Engineering Limitations

- All interfaces are implemented as software-level interactions.
- No physical spacecraft hardware is connected.
- No real RF transmission or reception is performed.
- CRC32 provides basic integrity checking, not secure communications.
- Communication latency, packet loss, and corruption are simulated.
- The documented interfaces are illustrative and are not flight-approved specifications.

## 10. Future Improvements

- Define detailed telemetry field ranges, units, and validity rules.
- Add command identifiers and structured response codes.
- Introduce message sequence numbers.
- Model communication timeouts, acknowledgements, and retries.
- Develop UART, SPI, I2C, CAN, and RS-422 software interface simulations.
- Add interface-level verification tests.
- Define formal interface requirements and verification criteria.
- Develop a more detailed packet format suitable for future embedded-system integration.