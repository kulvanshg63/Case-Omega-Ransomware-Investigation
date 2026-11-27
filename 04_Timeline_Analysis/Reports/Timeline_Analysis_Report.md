# Case Omega – Timeline Analysis Report

## 1. Purpose
This report correlates the synthetic system, login, network, and incident-response records supplied with this exercise to produce a chronological view of the fictional ransomware incident.

## 2. Data sources
- `Logs/system_events.csv` – synthetic server activity.
- `Logs/login_records.csv` – synthetic successful login records.
- `Logs/network_activity.csv` – synthetic firewall/network event.
- `Logs/incident_response_log.csv` – fictional helpdesk and containment actions.

## 3. Reconstructed timeline (IST, 27 November 2026)
| Time | Host/team | Event |
|---|---|---|
| 09:14:22 | SERVER-01 | Successful logon for `svc_backup` |
| 09:16:05 | WS-02 | Successful logon for `hospital_user` |
| 09:18:07 | SERVER-01 | New service installation named `UpdateHelper` |
| 09:21:43 | SERVER-01 | File modification activity in a shared test folder |
| 09:24:10 | FW-01 | Outbound connection to `192.0.2.25` |
| 09:27:32 | SERVER-01 | Multiple file changes in a test directory |
| 09:29:51 | SERVER-01 | Multiple file access failures |
| 09:32:00 | WS-02 | Fictional ransom message reported |
| 09:35:00 | IT-DESK | Incident response team notified |
| 09:42:00 | NET-OPS | Affected test VLAN isolated |

## 4. Interpretation
The records depict a sequence of logons, a service-installation event, file activity, an outbound connection, a reported ransom message, and subsequent incident escalation and containment. These events are consistent with a simulated ransomware scenario, but the dataset alone does not establish the attacker's identity, the initial access vector, successful data exfiltration, or actual encryption of hospital records.

## 5. Important limitations
- Every log entry is synthetic and was created for an academic simulation.
- No live hospital system, patient record, or production network was accessed.
- `192.0.2.25` is an address from the TEST-NET documentation range and is included only as an illustrative placeholder. It must not be treated as a real malicious IP address or operational indicator.
- Timestamps are assumed to be in Indian Standard Time (IST); no independent clock validation was performed.
- This is a demonstration timeline, not a forensic finding from a real incident.

## 6. Reproducibility
The optional script `Scripts/build_timeline.py` can rebuild a combined CSV from the supplied synthetic logs in a local Python environment. Running it is not required to use the prebuilt timeline.

## 7. Conclusion
The supplied synthetic records demonstrate how multiple log sources can be correlated into a chronological incident timeline. In a real investigation, original logs should be preserved, hashed, time-zone-normalized, and validated against system clock settings before conclusions are drawn.
