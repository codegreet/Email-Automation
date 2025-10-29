import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import schedule
import time
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

def send_email():
    sender_email = os.getenv("SENDER_EMAIL")
    receiver_email = os.getenv("RECEIVER_EMAIL")
    password = os.getenv("EMAIL_PASSWORD")

    subject = "Daily Reminder"
    body = "This is your daily reminder to stay focused and productive!"

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()

        print("✅ Email sent successfully!")
        with open("email_log.txt", "a") as f:
            f.write(f"Email sent at {datetime.now()}\n")

    except Exception as e:
        print(f"❌ Error: {e}")
        with open("email_log.txt", "a") as f:
            f.write(f"Error at {datetime.now()}: {e}\n")

# Schedule the job (daily at 9 AM)
schedule.every().day.at("09:00").do(send_email)

print("⏳ Daily email scheduler started. Waiting for next trigger...")

while True:
    schedule.run_pending()
    time.sleep(60)
