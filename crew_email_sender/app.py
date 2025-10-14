from flask import Flask, request, render_template, redirect, session, Response
import os
from dotenv import load_dotenv
from crew_agents import grammar_and_tone_agent, subject_clarity_agent, recipient_filter_agent
from email_logger import log_email, get_all_emails
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from io import StringIO
import csv

app = Flask(__name__)
app.secret_key = "your-secret-key"  # Change this in production!
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

def send_email(subject, body, to_emails):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = ', '.join(to_emails)
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.sendmail(EMAIL_ADDRESS, to_emails, msg.as_string())
        return True
    except Exception as e:
        print("Error:", e)
        return False

@app.route('/', methods=['GET', 'POST'])
def email_form():
    if request.method == 'POST':
        subject = request.form['subject']
        body = request.form['body']
        recipients_raw = request.form['recipients']
        recipients = [r.strip() for r in recipients_raw.split(',') if r.strip()]

        improved_subject = subject_clarity_agent(subject)
        improved_body = grammar_and_tone_agent(body)
        filtered_recipients = recipient_filter_agent(recipients)

        session['subject'] = improved_subject
        session['body'] = improved_body
        session['recipients'] = filtered_recipients

        return redirect('/preview')
    return render_template('form.html')

@app.route('/preview', methods=['GET', 'POST'])
def preview():
    if request.method == 'POST':
        subject = session.get('subject')
        body = session.get('body')
        recipients = session.get('recipients')

        success = send_email(subject, body, recipients)
        log_email(subject, body, recipients, status="sent" if success else "failed")

        return render_template('success.html', success=success)

    return render_template('preview.html',
                           subject=session.get('subject'),
                           body=session.get('body'),
                           recipients=session.get('recipients'))

@app.route('/dashboard')
def dashboard():
    emails = get_all_emails()
    emails = sorted(emails, key=lambda x: x["timestamp"], reverse=True)
    return render_template('dashboard.html', emails=emails)

@app.route('/email/<int:email_id>')
def email_detail(email_id):
    emails = get_all_emails()
    if 0 <= email_id < len(emails):
        return render_template('email_detail.html', email=emails[email_id], id=email_id)
    return "Email not found", 404

@app.route('/export')
def export_csv():
    emails = get_all_emails()
    si = StringIO()
    writer = csv.writer(si)
    writer.writerow(['Timestamp', 'Subject', 'Body', 'Recipients', 'Status'])

    for email in emails:
        writer.writerow([
            email.get('timestamp', ''),
            email.get('subject', ''),
            email.get('body', ''),
            ", ".join(email.get('recipients', [])),
            email.get('status', '')
        ])

    output = si.getvalue()
    return Response(output, mimetype='text/csv',
                    headers={"Content-Disposition": "attachment;filename=emails_export.csv"})
if __name__ == "__main__":
    app.run(debug=True)