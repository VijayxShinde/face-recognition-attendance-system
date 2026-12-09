from twilio.rest import Client
import os

client = Client(os.environ["TWILIO_ACCOUNT_SID"], os.environ["TWILIO_AUTH_TOKEN"])

client.messages.create(
    to=[os.environ["TWILIO_TO_PHONE_NUMBER"]],
    from_=os.environ["TWILIO_FROM_PHONE_NUMBER"],
    body="this is msg from python"
)