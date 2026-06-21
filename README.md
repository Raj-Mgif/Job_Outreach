# 📧 Job Outreach Email Automation

Automate personalized internship and job application emails using Python, Excel, and Gmail SMTP.

This project reads recruiter contacts from an Excel file, sends personalized emails with resume attachments, and logs successful and failed deliveries automatically.

## 🚀 Features

* Read contacts from Excel (`contacts.xlsx`)
* Personalized email for each recipient
* Automatic resume attachment
* Gmail SMTP integration
* Delivery logging (`sent_log.csv`)
* Error handling and retry tracking
* Configurable delay between emails
* Suitable for internship and job outreach campaigns

---

## 📂 Project Structure

```text
job-outreach/
│
├── send_emails.py
├── contacts.xlsx
├── resume.pdf
├── sent_log.csv
└── README.md
```

---

## 🛠 Tech Stack

* Python 3
* Pandas
* OpenPyXL
* SMTP
* Gmail App Passwords

---

## 📋 Prerequisites

* Python 3.9+
* Gmail Account
* Gmail App Password
* Internet Connection

Install required packages:

```bash
pip install pandas openpyxl
```

---

## 📊 Excel Format

Create a file named `contacts.xlsx`

| Name       | Company | Email                                     |
| ---------- | ------- | ----------------------------------------- |
| John Doe   | Amazon  | [john@amazon.com](mailto:john@amazon.com) |
| Jane Smith | Google  | [jane@google.com](mailto:jane@google.com) |

Example:

```csv
Name,Company,Email
Raj,Google,raj@example.com
Mandeep,Flipkart,mandeep@example.com
```

---

## 🔐 Gmail Setup

### 1. Enable Two-Factor Authentication

Go to:

https://myaccount.google.com/security

Enable:

* 2-Step Verification

### 2. Generate App Password

Open:

https://myaccount.google.com/apppasswords

Create a new app password.

Suggested App Name:

```text
Python Mailer
```

Google will generate a 16-character password.

Example:

```text
abcd efgh ijkl mnop
```

---

## ⚙️ Configuration

Open `send_emails.py`

Update:

```python
EMAIL = "yourgmail@gmail.com"
APP_PASSWORD = "your_app_password"
```

Example:

```python
EMAIL = "raj@gmail.com"
APP_PASSWORD = "abcdefghijklmnop"
```

---

## 📄 Resume Attachment

Place your resume inside the project folder:

```text
resume.pdf
```

The script automatically attaches it to every email.

---

## ▶️ Running the Project

Open terminal:

```bash
cd job-outreach
```

Run:

```bash
python send_emails.py
```

Example Output:

```text
[1] SENT -> hr@company.com
[2] SENT -> recruiter@company.com
[3] FAILED -> xyz@company.com
```

---

## 📝 Logging

The script automatically creates:

```text
sent_log.csv
```

Example:

| Email                                                 | Company | Status | Timestamp  |
| ----------------------------------------------------- | ------- | ------ | ---------- |
| [hr@company.com](mailto:hr@company.com)               | Amazon  | SENT   | 2026-06-22 |
| [recruiter@company.com](mailto:recruiter@company.com) | Google  | FAILED | 2026-06-22 |

Benefits:

* Track successful emails
* Track failed emails
* Retry failed contacts later

---

## 📧 Email Personalization

Supported variables:

```python
{name}
{company}
```

Example:

```text
Hi Raj,

I hope you are doing well.

I am interested in internship opportunities at Google.
```

---

## ⚠️ Best Practices

* Test with your own email first.
* Start with 5–10 emails.
* Verify resume attachment.
* Check spam folder placement.
* Use delays between emails.
* Avoid sending hundreds of emails at once.
* Personalize subject lines whenever possible.

---

## 🔮 Future Improvements

* HTML Email Templates
* Email Open Tracking
* Click Tracking
* Retry Failed Emails
* Multiple Resume Support
* Dynamic Subject Lines
* Company-Specific Templates
* Gmail API Integration

---

## 👨‍💻 Author

**Raj Kumar Mishra**

B.Tech CSE (AI/ML) – 2026

Portfolio:
https://porfolio-raj.vercel.app/

GitHub:
https://github.com/Raj-Mgif

---

## 📜 License

This project is licensed under the MIT License.
Feel free to modify and use it for educational and personal purposes.
