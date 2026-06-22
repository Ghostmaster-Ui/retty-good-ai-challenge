import os
import time
import threading
from dotenv import load_dotenv
from flask import Flask, request, Response
from bot.caller import make_call
from bot.persona import get_patient_response
import requests

load_dotenv()

app = Flask(__name__)
NGROK_URL = os.getenv("NGROK_URL")

# Global state
current_call = {"number": 1, "history": [], "transcript": []}
call_lock = threading.Lock()

TOTAL_CALLS = 10

@app.route("/incoming", methods=["GET", "POST"])
def incoming():
    with call_lock:
        call_num = current_call["number"]
        speech = request.form.get("SpeechResult", "")

        if speech:
            print(f"AGENT: {speech}")
            current_call["transcript"].append(f"AGENT: {speech}")
            current_call["history"].append({"role": "user", "content": speech})
            reply = get_patient_response(current_call["history"], scenario_index=call_num - 1)
            current_call["history"].append({"role": "assistant", "content": reply})
        else:
            reply = "Hello, I am calling to schedule an appointment."

        print(f"PATIENT: {reply}")
        current_call["transcript"].append(f"PATIENT: {reply}")

        with open(f"transcripts/call_{call_num:02d}.txt", "w") as f:
            f.write("\n".join(current_call["transcript"]))

    twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Gather input="speech" action="/incoming" method="POST" speechTimeout="auto" timeout="5">
        <Say voice="Polly.Joanna">{reply}</Say>
    </Gather>
</Response>"""
    return Response(twiml, mimetype="text/xml", headers={"ngrok-skip-browser-warning": "true"})

@app.route("/call_ended", methods=["POST"])
def call_ended():
    with call_lock:
        call_num = current_call["number"]
        print(f"\n--- Call {call_num} ended ---")

        if call_num < TOTAL_CALLS:
            current_call["number"] += 1
            current_call["history"] = []
            current_call["transcript"] = []
            print(f"Starting call {current_call['number']} in 10 seconds...")
            threading.Thread(target=start_next_call).start()
        else:
            print("All 10 calls completed!")

    return "", 200

def start_next_call():
    time.sleep(10)
    make_call(NGROK_URL, status_callback=f"{NGROK_URL}/call_ended")

if __name__ == "__main__":
    def begin():
        time.sleep(2)
        make_call(NGROK_URL, status_callback=f"{NGROK_URL}/call_ended")
    threading.Thread(target=begin).start()
    app.run(port=8080, debug=False)