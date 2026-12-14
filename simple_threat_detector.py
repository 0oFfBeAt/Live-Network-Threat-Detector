import pandas as pd
from sklearn.ensemble import IsolationForest
from scapy.all import sniff, IP, TCP, UDP

features = ['source_port', 'dest_port', 'packet_size']
training_data = []


def extract_features(packet):
    """Pulls source port, destination port, and size from TCP/UDP packets."""
    if packet.haslayer(IP) and (packet.haslayer(TCP) or packet.haslayer(UDP)):
        src_port = packet[TCP].sport if packet.haslayer(
            TCP) else packet[UDP].sport
        dst_port = packet[TCP].dport if packet.haslayer(
            TCP) else packet[UDP].dport
        packet_size = len(packet)
        return [src_port, dst_port, packet_size]
    return None

# --- PHASE 1: CAPTURE NORMAL TRAFFIC ---


def collect_baseline(packet):
    row = extract_features(packet)
    if row:
        training_data.append(row)


print("Phase 1: Learning normal network traffic (capturing 50 packets)...")
print("Tip: Open a webpage or scroll normally right now.")
sniff(count=50, filter="tcp or udp", prn=collect_baseline)

# --- PHASE 2: TRAIN THE AI MODEL ---
df = pd.DataFrame(training_data, columns=features)
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(df)
print(f"\nPhase 2: AI trained on {len(df)} live packets!")
print("Phase 3: Live Threat Detection started (Press Ctrl+C to stop)...\n")

# --- PHASE 3: LIVE DETECTION ---


def analyze_packet(packet):
    row = extract_features(packet)
    if row:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        src_port, dst_port, packet_size = row

        live_df = pd.DataFrame([row], columns=features)
        prediction = model.predict(live_df)[0]

        if prediction == -1:
            print(
                f"[!] THREAT DETECTED | {src_ip}:{src_port} -> {dst_ip}:{dst_port} | Size: {packet_size}B")
        else:
            print(
                f"[OK] Normal Traffic | {src_ip}:{src_port} -> {dst_ip}:{dst_port} | Size: {packet_size}B")


sniff(filter="tcp or udp", prn=analyze_packet)
