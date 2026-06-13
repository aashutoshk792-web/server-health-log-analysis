from database import get_connection

error = 0
warning = 0
info = 0

with open("server.log", "r") as file:
    logs = file.readlines()

for line in logs:

    if "ERROR" in line:
        error += 1

    elif "WARNING" in line:
        warning += 1

    elif "INFO" in line:
        info += 1

print("Errors :", error)
print("Warnings :", warning)
print("Info :", info)

conn = get_connection()

cursor = conn.cursor()

query = """
INSERT INTO log_metrics
(error_count, warning_count, info_count)
VALUES (%s,%s,%s)
"""

cursor.execute(
    query,
    (error, warning, info)
)

conn.commit()

conn.close()

print("Log Data Saved Successfully")
