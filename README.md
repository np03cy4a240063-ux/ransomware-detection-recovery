# LLM-assisted dual-layer ransomware detection and recovery

Final year project, BSc (Hons) Cybersecurity, Herald College Kathmandu / University of Wolverhampton.

A prototype that watches network traffic (Suricata) and file activity (Watchdog), groups alerts
into incidents, explains them with a local model (Ollama) and restores verified copies from
snapshots. Fixed rules decide on automatic action. The model only explains.

Status: early development. Folders other than `host/` are not implemented yet.

## Lab

- Host: MacBook Air M1, 8 GB, UTM
- Protected VM: Ubuntu Server 24.04 ARM64
- Attacker VM: Kali Linux ARM64

## Run the file watcher (inside the Ubuntu VM)

    ./scripts/setup_ubuntu.sh
    source .venv/bin/activate
    mkdir -p ~/lab-data
    python host/watcher.py ~/lab-data

## Layout

| Folder | Contents |
|---|---|
| network | Suricata rules |
| host | File watcher and baseline |
| correlation | Incident grouping and confidence score |
| triage | Ollama prompts and client |
| recovery | Snapshots, manifests, restore |
| dashboard | Flask app |
| simulator | Safe test simulator |
| tests | Unit tests |
| docs | Design, setup notes, results |

## Safety

Testing uses dummy data in an isolated virtual network. No real malware is used.

## UI design

Link: to be added
