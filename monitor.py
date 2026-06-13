import psutil
from database import get_connection
from email_alert import send_email

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage('C:/').percent

print("CPU Usage:", cpu)
print("Memory Usage:", memory)
print("Disk Usage:", disk)

conn = get_connection()
cursor = conn.cursor()

# Health Metrics Save

query = """
INSERT INTO health_metrics
(cpu_usage, memory_usage, disk_usage)
VALUES (%s, %s, %s)
"""

cursor.execute(query, (cpu, memory, disk))

# Alert System

if cpu > 80:
    cursor.execute(
        "INSERT INTO alerts(alert_message) VALUES(%s)",
        ("High CPU Usage Detected",)
    )

    send_email(
        "High CPU Usage Alert",
        f"Warning! CPU Usage is {cpu}%"
    )

if memory > 80:
    cursor.execute(
        "INSERT INTO alerts(alert_message) VALUES(%s)",
        ("High Memory Usage Detected",)
    )

    send_email(
        "High Memory Usage Alert",
        f"Warning! Memory Usage is {memory}%"
    )

if disk > 90:
    cursor.execute(
        "INSERT INTO alerts(alert_message) VALUES(%s)",
        ("High Disk Usage Detected",)
    )

    send_email(
        "High Disk Usage Alert",
        f"Warning! Disk Usage is {disk}%"
    )



conn.commit()

print("Data Inserted Successfully")
print("Alerts Checked Successfully")

conn.close()
