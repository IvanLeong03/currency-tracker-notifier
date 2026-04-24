import smtplib
from email.mime.text import MIMEText

GMAIL_ADDRESS = 'quantumoopsie@gmail.com'
GMAIL_APP_PASSWORD = 'jiknkobcnovoxvfx'

def send_alert(rate, target):
    subject = f'JPY/HKD Alert: Rate dropped to {rate:.6f}'
    body = f'The JPY/HKD rate has dropped to {rate:.6f}, below your target of {target}.'

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = GMAIL_ADDRESS
    msg['To'] = GMAIL_ADDRESS

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        server.sendmail(GMAIL_ADDRESS, GMAIL_ADDRESS, msg.as_string())
