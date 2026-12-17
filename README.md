# Live Network Threat Detector

A real-time network anomaly detector built with Python, Scapy, Pandas, and Scikit-learn's Isolation Forest. It learns a baseline from your live network traffic and flags unusual packets as they happen.

## How It Works

1. **Phase 1 – Baseline Capture:** Sniffs 50 live TCP/UDP packets from your network using Scapy.
2. **Phase 2 – Model Training:** Trains an `IsolationForest` model (`contamination=0.05`, `random_state=42`) on the captured packets using three features: `source_port`, `dest_port`, and `packet_size`.
3. **Phase 3 – Live Detection:** Continuously monitors incoming packets and prints whether each packet looks normal or anomalous until you press `Ctrl+C`.

## Tech Stack

- **Python** – Core scripting
- **Scapy** – Live packet sniffing (TCP/UDP)
- **Pandas** – Feature table formatting
- **Scikit-learn** – Unsupervised anomaly detection (`IsolationForest`)

## Setup & Usage

```bash
git clone [https://github.com/0oFfBeAt/Live-Network-Threat-Detector.git](https://github.com/0oFfBeAt/Live-Network-Threat-Detector.git)
cd Live-Network-Threat-Detector
pip install -r requirements.txt
```

> **Note:** On Windows, live packet capture with Scapy typically requires [Npcap](https://npcap.com/) installed. Depending on your OS permissions, you may need to run your terminal as Administrator (or with `sudo` on Linux/macOS).

Run the script:

```bash
python simple_threat_detector.py
```

Browse a webpage while Phase 1 collects the initial 50 packets. Press **`Ctrl+C`** anytime to stop live monitoring.

## Example Output

```text
Phase 1: Learning normal network traffic (capturing 50 packets)...
Tip: Open a webpage or scroll normally right now.

Phase 2: AI trained on 50 live packets!
Phase 3: Live Threat Detection started (Press Ctrl+C to stop)...

[OK] Normal Traffic | 192.168.1.10:54321 -> 198.51.100.12:443 | Size: 66B
[!] THREAT DETECTED | 192.168.1.10:55102 -> 203.0.113.5:8080 | Size: 1500B
```

## Next Improvements

- Add extra packet features (protocol type, TCP flags, packet rate)
- Save flagged alerts to a CSV log file
- Persist the trained model with `joblib` so it can be reused without retraining

## Usage Note

Intended for educational use and authorized monitoring on your own network.
