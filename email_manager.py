import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

class EmailManager:
    def __init__(self):
        self._SENDER = os.getenv("MY_EMAIL")
        self._RECEIVER = os.getenv("MY_OTHER_EMAIL")
        self._PASSWORD = os.getenv("EMAIL_PASSWORD")


    def send_message(self,name,email,phone_number,message):
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(self._SENDER,self._PASSWORD)
            connection.sendmail(
                from_addr=self._SENDER,
                to_addrs=self._RECEIVER,
                msg=f"Subject:SomeMessage\n\nName:{name}\nEmail:{email}\nPhone Number:{phone_number}\nMessage:{message}"
            )