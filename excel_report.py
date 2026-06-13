from openpyxl import Workbook
from database import get_connection


def generate_excel():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM health_metrics
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    wb = Workbook()
    ws = wb.active

    ws.title = "Health Metrics"

    ws.append([
        "ID",
        "CPU Usage",
        "Memory Usage",
        "Disk Usage",
        "Created At"
    ])

    for row in data:
        ws.append(row)

    wb.save("ServerHealthReport.xlsx")

    conn.close()

    print("Excel Report Generated Successfully")


if __name__ == "__main__":
    generate_excel()