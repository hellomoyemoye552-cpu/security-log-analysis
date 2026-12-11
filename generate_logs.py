
import os
import random
from datetime import datetime, timedelta

# Create logs folder
os.makedirs("logs", exist_ok=True)

users = ["ali", "ahmed", "sara", "usman"]
ips = ["192.168.1.10", "192.168.1.15", "192.168.1.20"]

# Generate authentication logs
with open("logs/auth.log", "w") as file:
    for i in range(50):
        user = random.choice(users)
        ip = random.choice(ips)
        hour = random.randint(8, 17)
        minute = random.randint(0, 59)

        status = random.choice([
            "Accepted password",
            "Accepted password",
            "Failed password"
        ])

        file.write(
            f"Dec 10 {hour:02d}:{minute:02d}:00 server sshd: "
            f"{status} for {user} from {ip}\n"
        )

# Generate website access logs
with open("logs/access.log", "w") as file:
    for i in range(50):
        ip = random.choice(ips)
        status = random.choice([200, 200, 200, 404, 500])

        file.write(
            f'{ip} - - [10/Dec/2026:09:00:00] '
            f'"GET /index.html HTTP/1.1" {status} 1024\n'
        )

# Generate Windows event logs
with open("logs/windows_events.log", "w") as file:
    events = [
        "EventID=4624 Login successful",
        "EventID=4625 Login failed",
        "EventID=4634 User logged out"
    ]

    for i in range(30):
        file.write(random.choice(events) + "\n")

print("Sample log files generated successfully!")
