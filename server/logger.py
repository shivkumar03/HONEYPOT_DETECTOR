import json
from datetime import datetime

LOG_FILE = "attacks.json"

def log_attack(ip, port, data):
    log_entry = {
        "timestamp": str(datetime.now()),
        "attacker_ip": ip,
        "port": port,
        "payload": data
    }

    try:
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)
    except:
        logs = []

    logs.append(log_entry)

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

    print(f"[ALERT] Attack from {ip} on port {port}")