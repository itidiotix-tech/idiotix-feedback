from flask import Flask, request, render_template_string
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

app = Flask(__name__)

# ==============================
# EMAIL SETTINGS
# ==============================
gmail_user = "it.idiotix@gmail.com"
import os
gmail_password = os.environ.get("gmdhgcnyeligxtgm")

# ==============================
# HTML PAGE
# ==============================
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Idiotix Tech Feedback</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f6f8;
            padding: 40px;
        }
        .card {
            background: white;
            padding: 30px;
            border-radius: 10px;
            max-width: 500px;
            margin: auto;
            box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
        }
        input, textarea, select {
            width: 100%;
            padding: 8px;
            margin-top: 5px;
            margin-bottom: 15px;
        }
        button {
            background-color: #007bff;
            color: white;
            padding: 10px;
            border: none;
            width: 100%;
            cursor: pointer;
            border-radius: 5px;
        }
        button:hover {
            background-color: #0056b3;
        }
    </style>
</head>
<body>
    <div class="card">
        <h2>Idiotix Tech Service Feedback</h2>
        <form method="POST">

            <label>Customer Name:</label>
            <input type="text" name="customer_name" required>

            <label>Customer Email:</label>
            <input type="email" name="customer_email">

            <label>Agent Name:</label>
            <input type="text" name="agent_name" required>

            <label>Service Type:</label>
            <select name="service_type">
                <option>Device Repair</option>
                <option>Software Installation</option>
                <option>Virus Removal</option>
                <option>Consultation</option>
                <option>Other</option>
            </select>

            <label>Rating (1-5):</label>
            <input type="number" name="rating" min="1" max="5" required>

            <label>Would you recommend us?</label>
            <select name="recommend">
                <option>Yes</option>
                <option>No</option>
            </select>

            <label>Additional Comments:</label>
            <textarea name="comment" rows="4"></textarea>

            <button type="submit">Submit Feedback</button>

        </form>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":

        customer_name = request.form.get("customer_name")
        customer_email = request.form.get("customer_email")
        agent_name = request.form.get("agent_name")
        service_type = request.form.get("service_type")
        rating = request.form.get("rating")
        recommend = request.form.get("recommend")
        comment = request.form.get("comment")

        date_submitted = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        subject = f"🚨 New Feedback - {rating}/5"

        body = f"""
==============================
IDIOTIX TECH NEW FEEDBACK
==============================

Date: {date_submitted}

Customer Name: {customer_name}
Customer Email: {customer_email}

Agent Name: {agent_name}
Service Type: {service_type}

Rating: {rating}/5
Would Recommend: {recommend}

Additional Comments:
{comment}

==============================
"""

        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = gmail_user
        msg["To"] = gmail_user

        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(gmail_user, gmail_password)
                server.send_message(msg)
            return "<h3>✅ Thank you! Your feedback has been submitted.</h3>"
        except Exception as e:
            return f"<h3>❌ Error sending email:</h3><pre>{e}</pre>"

    return render_template_string(HTML_PAGE)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
