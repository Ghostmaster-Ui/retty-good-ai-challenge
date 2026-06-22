import os
from twilio.rest import Client

def make_call(webhook_base_url, status_callback=None):
    client = Client(
        os.getenv("TWILIO_ACCOUNT_SID"),
        os.getenv("TWILIO_AUTH_TOKEN")
    )

    params = {
        "to": os.getenv("TARGET_NUMBER"),
        "from_": os.getenv("TWILIO_PHONE_NUMBER"),
        "url": f"{webhook_base_url}/incoming",
        "record": True,
    }
    if status_callback:
        params["status_callback"] = status_callback
        params["status_callback_event"] = ["completed"]

    call = client.calls.create(**params)
    print(f"Call started: {call.sid}")
    return call.sid