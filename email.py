import smtplib
import time
from email.mime.text import MIMEText

sender = "sanjinimuniyandi@gmail.com"
password = "hqdj udbq hvqz aauh"
receivers = ["suryagkash2007@gmail.com","rishika07r@gmail.com","sanjini9342@gmail.com"]

with open("index.html", "r", encoding="utf-8") as f:
    html_content = f.read()

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender, password)
    for receiver in receivers:
        msg = MIMEText(html_content, "html")
        msg["Subject"] = "Test Mail"
        msg["From"] = sender
        msg["To"] = receiver
        server.sendmail(sender, receiver, msg.as_string())
        time.sleep(60)

print("Mail sent successfully")