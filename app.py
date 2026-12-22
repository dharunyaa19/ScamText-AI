
from flask import Flask, render_template, request, redirect, url_for, Response
import joblib
import re
import sqlite3
import csv
import io
from datetime import datetime

app = Flask(__name__)

model = joblib.load("scam_model.pkl")

suspicious_keywords = [
    "otp", "bank", "password", "verify", "blocked",
    "urgent", "click here", "account suspended",
    "winner", "prize", "claim now", "free",
    "upi", "pin", "limited time"
]


def create_database():
    conn = sqlite3.connect("history.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT,
            result TEXT,
            risk_score REAL,
            checked_at TEXT
        )
    """)

    conn.commit()
    conn.close()


create_database()


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    risk_score = None
    detected_keywords = []
    detected_links = []
    message = ""

    if request.method == "POST":

        message = request.form["message"]

        prediction = model.predict([message])[0]
        result = prediction

        probabilities = model.predict_proba([message])[0]
        risk_score = round(max(probabilities) * 100, 2)

        for keyword in suspicious_keywords:
            pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

            if re.search(pattern, message, re.IGNORECASE):
                detected_keywords.append(keyword)

        url_pattern = r'https?://[^\s<>"\']+|www\.[^\s<>"\']+'

        detected_links = re.findall(
            url_pattern, message, re.IGNORECASE
        )

        conn = sqlite3.connect("history.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO history
            (message, result, risk_score, checked_at)
            VALUES (?, ?, ?, ?)
        """, (
            message,
            result,
            risk_score,
            datetime.now().strftime("%d-%m-%Y %I:%M %p")
        ))

        conn.commit()
        conn.close()

    conn = sqlite3.connect("history.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT message, result, risk_score, checked_at
        FROM history
        ORDER BY id DESC
        LIMIT 10
    """)

    history = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM history")
    total_count = cursor.fetchone()[0]

    conn.close()
    if result:
        return render_template(
            "result.html",
            result=result,
            risk_score=risk_score,
            detected_keywords=detected_keywords,
            detected_links=detected_links,
            message=message
        )

    return render_template(
        "index.html",
        result=None,
        risk_score=None,
        detected_keywords=[],
        detected_links=[],
        message="",
        history=history,
        total_count=total_count
    )


# CSV Download Route

# CSV Download Route

@app.route("/download-report")
def download_report():

    conn = sqlite3.connect("history.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT message, result, risk_score, checked_at
        FROM history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Message",
        "Result",
        "Risk Score",
        "Date & Time"
    ])

    writer.writerows(records)

    response = Response(
        output.getvalue(),
        mimetype="text/csv"
    )

    response.headers["Content-Disposition"] = (
        "attachment; filename=ScamText_AI_Report.csv"
    )

    return response


# Clear History Route

@app.route("/clear-history", methods=["POST"])
def clear_history():

    conn = sqlite3.connect("history.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM history")

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
