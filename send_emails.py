import pandas as pd
import smtplib
import ssl
import time
import csv
from datetime import datetime
from email.message import EmailMessage

# =========================
# CONFIGURATION
# =========================

EMAIL = "your email"
APP_PASSWORD = "your password"

RESUME_PATH = "resume.pdf"

SUBJECT = (
    "2026 CSE (AI/ML) Student | "
    "Full Stack & AI Internship Application"
)

DELAY_SECONDS = 45

# =========================
# LOAD CONTACTS
# =========================

contacts = pd.read_excel("contacts.xlsx")

# =========================
# EMAIL TEMPLATE
# =========================

EMAIL_TEMPLATE = """
Hi {name},

I hope you are doing well.

My name is Raj Kumar Mishra, and I am a final-year B.Tech Computer Science Engineering (AI/ML) student graduating in 2026.

I am reaching out to express my interest in internship or entry-level opportunities at {company}.

My skills include:

• React.js
• Next.js
• JavaScript
• TypeScript
• Node.js
• Express.js
• FastAPI
• MongoDB
• PostgreSQL
• Python
• AI/ML

Projects:
• AI-Powered Resume Analysis Platform
• Golf Charity Full Stack Application
• Multimodal Song Valence Prediction System

Portfolio:
https://porfolio-raj.vercel.app/

GitHub:
https://github.com/Raj-Mgif

I have attached my resume for your consideration.

Thank you for your time and consideration.

Best Regards,

Raj Kumar Mishra
B.Tech CSE (AI/ML) - 2026
"""

# =========================
# CREATE LOG FILE
# =========================

try:
    with open("sent_log.csv", "x", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Email",
            "Company",
            "Status",
            "Timestamp",
            "Message"
        ])
except FileExistsError:
    pass

# =========================
# SMTP LOGIN
# =========================

context = ssl.create_default_context()

with smtplib.SMTP_SSL(
    "smtp.gmail.com",
    465,
    context=context
) as smtp:

    smtp.login(
        EMAIL,
        APP_PASSWORD
    )

    # =========================
    # SEND EMAILS
    # =========================

    for index, row in contacts.iterrows():

        name = str(row["Name"]).strip()
        company = str(row["Company"]).strip()
        recipient = str(row["Email"]).strip()

        try:

            body = EMAIL_TEMPLATE.format(
                name=name,
                company=company
            )

            msg = EmailMessage()

            msg["Subject"] = SUBJECT
            msg["From"] = EMAIL
            msg["To"] = recipient

            msg.set_content(body)

            # Attach Resume

            with open(
                RESUME_PATH,
                "rb"
            ) as file:

                msg.add_attachment(
                    file.read(),
                    maintype="application",
                    subtype="pdf",
                    filename="Raj_Kumar_Mishra_Resume.pdf"
                )

            smtp.send_message(msg)

            print(
                f"[{index + 1}] SENT -> {recipient}"
            )

            with open(
                "sent_log.csv",
                "a",
                newline="",
                encoding="utf-8"
            ) as f:

                writer = csv.writer(f)

                writer.writerow([
                    recipient,
                    company,
                    "SENT",
                    datetime.now(),
                    ""
                ])

            time.sleep(DELAY_SECONDS)

        except Exception as e:

            print(
                f"[{index + 1}] FAILED -> {recipient}"
            )

            print(e)

            with open(
                "sent_log.csv",
                "a",
                newline="",
                encoding="utf-8"
            ) as f:

                writer = csv.writer(f)

                writer.writerow([
                    recipient,
                    company,
                    "FAILED",
                    datetime.now(),
                    str(e)
                ])

print("\nFinished sending emails.")