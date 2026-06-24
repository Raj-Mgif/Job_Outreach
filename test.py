# for test the google account

import smtplib
import ssl

EMAIL = "your email"
APP_PASSWORD = "your password"

context = ssl.create_default_context()

with smtplib.SMTP_SSL(
    "smtp.gmail.com",
    465,
    context=context
) as server:

    server.login(
        EMAIL,
        APP_PASSWORD
    )

print("Login Successful!")