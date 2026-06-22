import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))

calls = client.calls.list(limit=20)
for call in calls:
    print(f"Call SID: {call.sid}")
    print(f"Duration: {call.duration}s")
    print(f"Status: {call.status}")
    print(f"Start: {call.start_time}")
    print("---")
    
    recordings = client.recordings.list(call_sid=call.sid)
    for rec in recordings:
        print(f"  Recording SID: {rec.sid}")
        print(f"  URL: https://api.twilio.com{rec.uri}")
