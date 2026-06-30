import pandas as pd
import random
from datetime import datetime, timedelta

def generate_adv_logs(num_rows=200):
    ips = [f"192.168.1.{i}" for i in range(1, 10)]
    users = ["admin", "guest", "jdoe", "msmith", "root"]
    events = ["login_success", "failed_login", "file_access", "port_scan"]
    
    data = []
    base_time = datetime.now() - timedelta(hours=24)

    for i in range(num_rows):
        # Move time forward slightly for each log
        log_time = base_time + timedelta(seconds=random.randint(10, 60))
        base_time = log_time # Increment base
        
        ip = random.choice(ips)
        user = random.choice(users)
        event = random.choice(events)
        
        # Add a "payload" column for more advanced detection (SQLi/XSS)
        payload = ""
        
        # Randomly insert attacks
        roll = random.random()
        if roll < 0.05: # 5% chance of SQL Injection attempt
            event = "failed_login"
            user = "' OR '1'='1"
            payload = "SELECT * FROM users WHERE username = '' OR '1'='1'"
        elif roll < 0.10: # 5% chance of unusual time login
            log_time = log_time.replace(hour=3, minute=random.randint(0, 59))
            event = "login_success"
            user = "admin"
        
        data.append({
            "timestamp": log_time.strftime("%Y-%m-%d %H:%M:%S"),
            "ip": ip,
            "user": user,
            "event": event,
            "payload": payload
        })

    # Add a massive volume spike (DDoS simulation)
    spike_time = datetime.now()
    for _ in range(50):
        data.append({
            "timestamp": spike_time.strftime("%Y-%m-%d %H:%M:%S"),
            "ip": "10.0.0.99",
            "user": "N/A",
            "event": "connection_attempt",
            "payload": ""
        })

    df = pd.DataFrame(data)
    df.to_csv("data/sample_logs.csv", index=False)
    print("Generated advanced_logs.csv with 250+ entries and 4 attack types.")

if __name__ == "__main__":
    generate_adv_logs()