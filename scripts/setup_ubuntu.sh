#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
sudo apt update
sudo apt install -y python3-venv suricata auditd
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
echo "Done. Install Ollama separately from ollama.com"
