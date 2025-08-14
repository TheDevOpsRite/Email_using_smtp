import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# credentials for the email account
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587 # TLS port
SENDER_EMAIL = 'devopsrite@gmail.com'
SENDER_PASSWORD = 'ecrf attl lvzw rdzh'  # Replace with your actual password
RECIEVER_EMAIL = 'devopsrite@gmail.com'


#create a emal
msg = MIMEMultipart()
msg['From'] = SENDER_EMAIL
msg['To'] = RECIEVER_EMAIL
msg['Subject'] = 'Test Email from Python Script'

body_text = """
Hello , This is a test email sent from a Python script.
Hope you are doing well!
Best regards,
Your Name
DevOpsRite Team
"""

msg.attach(MIMEText(body_text, 'plain'))

try:
    # Connect to the SMTP server
    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()  # Upgrade the connection to a secure encrypted SSL/TLS connection
    server.login(SENDER_EMAIL, SENDER_PASSWORD)  # Login to the email account

    # Send the email
    server.sendmail(SENDER_EMAIL, RECIEVER_EMAIL, msg.as_string())
    print("Email sent successfully!")
    
except Exception as e:
    print(f"Failed to send email: {e}")
    
finally:
    server.quit()
    print("Connection closed.")        