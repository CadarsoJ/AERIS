# AERIS Requirements

Convention: "shall" means mandatory. Every requirement must be linked to at
least one test (see the Verification column, filled in during Phase 3).

## Communication
| ID | Requirement | Verification |
|----|-------------|--------------|
| REQ-COM-001 | A frame shall contain SOF, version, type, length, sequence counter, payload and CRC16. | |
| REQ-COM-002 | The system shall discard frames with an invalid CRC and increment an error counter. | |
| REQ-COM-003 | The parser shall resynchronise after garbage data or a truncated frame and accept the next valid frame. | |
| REQ-COM-004 | The parser shall reject frames whose declared length exceeds the maximum allowed. | |

## Processing and limits
| ID | Requirement | Verification |
|----|-------------|--------------|
| REQ-PRC-001 | The system shall process altitude, airspeed and outside air temperature at 10 Hz. | |
| REQ-PRC-002 | Each parameter shall have configurable minimum and maximum limits. | |
| REQ-PRC-003 | An alert shall be raised only after N consecutive out-of-range samples (N configurable, default 3). | |
| REQ-PRC-004 | An alert shall be cleared only when the value returns within range by a configurable hysteresis margin. | |

## Fault detection
| ID | Requirement | Verification |
|----|-------------|--------------|
| REQ-FLT-001 | If no valid frame is received for more than 500 ms, the system shall enter FAULT. | |
| REQ-FLT-002 | If a parameter holds exactly the same value for M samples, it shall be flagged as suspect (WARNING). | |
| REQ-FLT-003 | A change between samples exceeding the maximum physical rate of that parameter shall mark the data as invalid. | |
| REQ-FLT-004 | A gap in the sequence counter shall be logged as frame loss. | |

## System state
| ID | Requirement | Verification |
|----|-------------|--------------|
| REQ-STA-001 | The system shall have the states NORMAL, WARNING and FAULT, with documented transitions. | |
| REQ-STA-002 | Leaving FAULT shall require K consecutive valid frames. | |

## Performance and real-time
| ID | Requirement | Verification |
|----|-------------|--------------|
| REQ-PRF-001 | Latency from data arrival to alert emission shall be below 100 ms at the 95th percentile. | |
| REQ-RTS-001 | Queues shall have a fixed size and there shall be no dynamic allocation after startup; the full-queue policy shall be documented. | |
