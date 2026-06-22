# Architecture

## How It Works

The voice bot uses Twilio to place outbound calls to Pretty Good AI's test line. When a call connects, Twilio hits a Flask webhook (`/incoming`) hosted via Cloudflare Tunnel. The webhook receives the agent's speech (transcribed by Twilio's built-in speech recognition), passes the full conversation history to Claude (claude-sonnet-4-6) with a patient persona prompt, and returns the patient's next response as TwiML for Twilio to speak aloud. This creates a real-time back-and-forth conversation loop between our bot and their AI agent.

## Design Choices

I chose Twilio for telephony because it handles both outbound calling and speech recognition natively, keeping the stack simple. Claude drives the patient personas because it produces natural, contextually appropriate responses that sound like real patients rather than scripted bots. Cloudflare Tunnel replaces ngrok because it has no interstitial warning pages that interfere with Twilio webhooks. Each call uses a different patient scenario (scheduling, refills, cancellations, urgent care, edge cases) to maximize coverage. Calls run sequentially with a 10-second gap between them, triggered automatically via Twilio's status callback webhook so no manual intervention is needed after the first run.
