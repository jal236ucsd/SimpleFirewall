# SimpleFirewall

## Project Overview

SimpleFirewall is a Python-based cybersecurity project focused on network packet inspection, rule-based filtering, and security logging.

The purpose of this project is to understand how firewalls inspect network traffic, make filtering decisions, and protect network resources. Development will start with a basic filtering engine and progress toward Linux firewall integration.

## Learning Objectives

- Understand network packets, IP addresses, ports, and protocols.
- Understand how firewalls process network traffic.
- Develop a rule-based packet filtering engine.
- Implement security event logging.
- Develop Linux and Python skills.
- Practice version control and technical documentation.
- Apply cybersecurity concepts through hands-on testing.

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Ubuntu (WSL) | Linux development environment |
| Python 3 | Firewall development |
| Scapy | Packet creation and inspection |
| nftables | Future Linux firewall integration |
| Wireshark | Network packet analysis |
| Git | Version control |
| GitHub | Remote repository and project documentation |
| GitHub CLI | Repository authentication |
| VS Code | Code development |
| Python venv | Dependency isolation |

## Project Structure

| File or Directory | Purpose |
|---|---|
| `firewall.py` | Main firewall logic |
| `rules.json` | Firewall filtering rules |
| `logger.py` | Security event logging |
| `requirements.txt` | Python dependencies |
| `README.md` | Project documentation |
| `.gitignore` | Files excluded from version control |
| `tests/` | Firewall testing |
| `venv/` | Local Python virtual environment |

## Planned Features

- Source and destination IP address filtering.
- Source and destination port filtering.
- TCP, UDP, and ICMP protocol identification.
- Allow and deny rules.
- Configurable firewall rules.
- Packet inspection.
- Security event logging.
- Automated testing.
- Linux firewall integration.

## Development Roadmap

### Phase 1 — Environment Preparation

- [x] Configure Ubuntu development environment.
- [x] Create project directory.
- [x] Create Python virtual environment.
- [x] Initialize local Git repository.
- [x] Create remote GitHub repository.
- [x] Configure GitHub authentication.
- [x] Verify tools and dependencies.
- [x] Finalize project documentation.

### Phase 2 — Networking Fundamentals

- [X] Understand the TCP/IP model.
- [X] Understand network packet structures.
- [X] Learn IP addressing and ports.
- [X] Understand TCP, UDP, and ICMP.
- [X] Understand firewall filtering decisions.

### Phase 3 — Packet Inspection

- [X] Learn Scapy fundamentals.
- [X] Create synthetic network packets.
- [X] Extract packet header information.
- [X] Identify network protocols.

### Phase 4 — Firewall Rule Engine

- [ ] Define firewall rule structure.
- [ ] Load rules from a JSON file.
- [ ] Implement rule matching.
- [ ] Implement allow and deny decisions.
- [ ] Define default firewall behavior.

### Phase 5 — Security Logging

- [ ] Record packet filtering decisions.
- [ ] Record timestamps and packet information.
- [ ] Organize security logs.

### Phase 6 — Testing and Validation

- [ ] Create test cases.
- [ ] Verify rule accuracy.
- [ ] Test invalid inputs.
- [ ] Document limitations.
- [ ] Correct identified errors.

### Phase 7 — Linux Firewall Integration

- [ ] Study nftables architecture.
- [ ] Evaluate Linux firewall integration.
- [ ] Test enforcement in an isolated environment.

## Development Principles

- Understand each concept before implementation.
- Develop and test individual components.
- Follow secure coding practices.
- Protect credentials and sensitive information.
- Document technical decisions.
- Maintain a clear version control history.

## Security and Testing

This project is for educational purposes. All testing will occur in authorized, isolated environments.

The initial implementation will use synthetic packets to test filtering logic without modifying live network traffic.

SimpleFirewall is not intended to replace a production firewall.

### Packet Inspection

Implemented a reusable packet-parsing function using Python and Scapy.

- Extracts IPv4 source and destination addresses.
- Identifies TCP, UDP, and ICMP protocols.
- Extracts TCP and UDP port numbers.
- Handles missing port fields in ICMP packets.
- Rejects non-IPv4 packets and unsupported protocols.
- Returns a consistent dictionary for firewall rule evaluation.

All five planned manual tests passed using synthetic packets without transmitting network traffic.

## Project Status

**Current phase:** Firewall Rule Engine

**Development status:** Packet parser implemented and manually tested.

This repository documents the development process, technical concepts, implementation decisions, and lessons learned throughout the project.