import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.text import MIMEText

def send_email_report(coach_name, report_path):
    EMAIL_USER = os.getenv("EMAIL_USER")
    EMAIL_PASS = os.getenv("EMAIL_PASS")
    MANAGER_EMAIL = os.getenv("MANAGER_EMAIL")

    if not all([EMAIL_USER, EMAIL_PASS, MANAGER_EMAIL]):
        raise ValueError("Missing EMAIL_USER, EMAIL_PASS, or MANAGER_EMAIL in environment variables.")

    try:
        # Setup email
        msg = MIMEMultipart()
        msg['From'] = EMAIL_USER
        msg['To'] = MANAGER_EMAIL
        msg['Subject'] = f"1:1 Interview Report - {coach_name}"

        body = f"Hi,\n\nPlease find attached the 1:1 interview report for {coach_name}.\n\nBest,\nFeedback Bot"
        msg.attach(MIMEText(body, 'plain'))

        # Attach PDF
        with open(report_path, 'rb') as f:
            part = MIMEApplication(f.read(), _subtype="pdf")
            part.add_header('Content-Disposition', f'attachment; filename="{os.path.basename(report_path)}"')
            msg.attach(part)

        # Send email via Gmail SMTP with TLS
        print("Connecting to SMTP server...")
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            print("Logging in...")
            server.login(EMAIL_USER, EMAIL_PASS)
            print(f"Sending email to {MANAGER_EMAIL}...")
            server.send_message(msg)
            print("✅ Email sent successfully!")

    except smtplib.SMTPAuthenticationError:
        print("❌ Authentication failed. Make sure you're using a Gmail App Password.")
        raise

    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        raise
