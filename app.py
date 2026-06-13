from flask import Flask, render_template, send_file, request, redirect, session
from database import get_connection

app = Flask(__name__)

app.secret_key = "server_health_secret_key"


# ==========================
# LOGIN PAGE
# ==========================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM users
            WHERE username=%s
            AND password=%s
            """,
            (username, password)
        )

        user = cursor.fetchone()

        if user:

            cursor.execute(
                """
                INSERT INTO user_activity(username, action)
                VALUES(%s, %s)
                """,
                (username, "Login")
            )

            conn.commit()
            conn.close()

            session["user"] = username

            return redirect("/")

        conn.close()

        return "Invalid Username or Password"

    return render_template("login.html")


# ==========================
# LOGOUT
# ==========================

@app.route("/logout")
def logout():

    if "user" in session:

        username = session["user"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO user_activity(username, action)
            VALUES(%s, %s)
            """,
            (username, "Logout")
        )

        conn.commit()
        conn.close()

    session.pop("user", None)

    return redirect("/login")


# ==========================
# DASHBOARD
# ==========================

@app.route("/")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    conn = get_connection()
    cursor = conn.cursor()

    # Health Metrics
    cursor.execute("""
        SELECT *
        FROM health_metrics
        ORDER BY id DESC
    """)
    data = cursor.fetchall()

    # Latest Log Metrics
    cursor.execute("""
        SELECT *
        FROM log_metrics
        ORDER BY id DESC
        LIMIT 1
    """)
    log_data = cursor.fetchone()

    # Recent Alerts
    cursor.execute("""
        SELECT *
        FROM alerts
        ORDER BY id DESC
        LIMIT 5
    """)
    alerts = cursor.fetchall()

    # Recent User Activity
    cursor.execute("""
        SELECT *
        FROM user_activity
        ORDER BY id DESC
        LIMIT 5
    """)
    activities = cursor.fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        data=data,
        log_data=log_data,
        alerts=alerts,
        activities=activities,
        username=session["user"]
    )


# ==========================
# PDF DOWNLOAD
# ==========================

@app.route("/download-report")
def download_report():

    return send_file(
        "ServerHealthReport.pdf",
        as_attachment=True
    )


# ==========================
# EXCEL DOWNLOAD
# ==========================

@app.route("/download-excel")
def download_excel():

    return send_file(
        "ServerHealthReport.xlsx",
        as_attachment=True
    )


# ==========================
# RUN APP
# ==========================

if __name__ == "__main__":
    app.run(debug=True)