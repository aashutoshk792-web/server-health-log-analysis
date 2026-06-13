from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

from database import get_connection


def generate_pdf():

    pdf = SimpleDocTemplate(
        "ServerHealthReport.pdf"
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "Server Health Monitoring Report",
            styles["Title"]
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM health_metrics
        ORDER BY id DESC
        LIMIT 10
    """)

    data = cursor.fetchall()

    for row in data:

        text = (
            f"CPU: {row[1]}% | "
            f"Memory: {row[2]}% | "
            f"Disk: {row[3]}% | "
            f"Time: {row[4]}"
        )

        elements.append(
            Paragraph(
                text,
                styles["Normal"]
            )
        )

        elements.append(
            Spacer(1, 10)
        )

    conn.close()

    pdf.build(elements)

    print("PDF Generated Successfully")


if __name__ == "__main__":
    generate_pdf()