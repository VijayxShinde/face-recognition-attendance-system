# Vijay's Face Recognition Attendance System

A Python desktop application for managing student records and marking attendance with face recognition.

## Requirements

- Python
- MySQL
- The Python packages imported by the application, including OpenCV, Pillow, pandas, and `mysql-connector-python`

## Setup

1. Create the MySQL database using the SQL files in `database/`.
2. In the Python files, replace the MySQL password placeholder `_Your_Password_` with your local MySQL password.
3. Configure the Twilio environment variables below if you want to send SMS messages. Keep the actual values private.
4. Start the application with `python main.py`.

PowerShell environment-variable names used by the SMS feature:

```powershell
$env:TWILIO_ACCOUNT_SID = "<your-account-sid>"
$env:TWILIO_AUTH_TOKEN = "<your-auth-token>"
$env:TWILIO_TO_PHONE_NUMBER = "<recipient-phone-number>"
$env:TWILIO_FROM_PHONE_NUMBER = "<your-twilio-phone-number>"
```

## Certificates

Certificate images and links can be added here.

## Data and privacy

The local `data/` face-image dataset, generated face classifier, and attendance exports are excluded from Git because they may contain biometric or personal information. Review all project files and get permission from the people represented before sharing any such data.
