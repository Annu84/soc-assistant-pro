import pandas as pd
from datetime import datetime
import os

def detect_anomalies(csv_path="data/sample_logs.csv"):
    if not os.path.exists(csv_path):
        return ["ERROR: No logs found. Generate some first."]
        
    df = pd.read_csv(csv_path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    suspicious_events = []

    # --- Rule 1: Brute Force ---
    failed = df[df["event"] == "failed_login"]
    if not failed.empty:
        failed_counts = failed.groupby("ip").size()
        brute_force_ips = failed_counts[failed_counts >= 5]
        for ip, count in brute_force_ips.items():
            user = failed[failed["ip"] == ip]["user"].iloc[0]
            suspicious_events.append(f"BRUTE FORCE: IP {ip} had {count} failed login attempts targeting '{user}'")

    # --- Rule 2: SQL Injection Pattern Detection ---
    sqli_patterns = ["' OR", "SELECT", "UNION", "DROP", "--"]
    sqli_matches = df[df["user"].str.contains("|".join(sqli_patterns), na=False, case=False)]
    for _, row in sqli_matches.iterrows():
        suspicious_events.append(f"SQL INJECTION: IP {row['ip']} used suspicious payload in username: {row['user']}")

    # --- Rule 3: Time-based Anomaly ---
    night_logins = df[(df["event"] == "login_success") & (df["timestamp"].dt.hour >= 1) & (df["timestamp"].dt.hour <= 5)]
    for _, row in night_logins.iterrows():
        suspicious_events.append(f"SUSPICIOUS ACCESS: User '{row['user']}' logged in at {row['timestamp'].strftime('%H:%M')} (After-hours)")

    # --- Rule 4: Volume Spike ---
    df['minute'] = df['timestamp'].dt.floor('min')
    volume_check = df.groupby(['ip', 'minute']).size()
    spikes = volume_check[volume_check > 20]
    for (ip, minute), count in spikes.items():
        suspicious_events.append(f"VOLUME SPIKE: IP {ip} sent {count} requests at {minute.strftime('%H:%M')} (Potential DoS)")

    return suspicious_events

if __name__ == "__main__":
    if not os.path.exists("data"): os.makedirs("data")
    generator = __import__('1_log_generator')
    generate_adv_logs = generator.generate_adv_logs
    generate_adv_logs()
    
    events = detect_anomalies()
    print(f"--- Detected {len(events)} suspicious events ---")
    for e in events: print("[!]", e)