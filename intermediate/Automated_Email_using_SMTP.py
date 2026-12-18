import smtplib

my_email="sender@gmail.com"
# Application-specific password generated from your Google account settings for enhanced security
password="abcd" #Replace with actual application-specific password

with smtplib.SMTP("smtp.gmail.com") as connection:
    connection.starttls()
    connection.login(user=my_email, password=password)
    connection.sendmail(from_addr=my_email, to_addrs="recipient@gmail.com", msg="Subject:Hello\n\nThis is the body of the email.")
