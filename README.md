# Pretty Good AI Voice Bot Challenge

An automated voice bot that calls Pretty Good AI's test line, simulates realistic patient scenarios, records conversations, and identifies bugs in their AI agent.

## Setup

1. Clone the repo and install dependencies:

```bash
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and fill in your API keys:

```bash
cp .env.example .env
```

3. Start Cloudflare tunnel:

```bash
cloudflared tunnel --url http://localhost:8080
```

4. Update `NGROK_URL` in `.env` with the tunnel URL.
5. Run the bot:

```bash
python main.py
```

This will automatically run 10 calls back to back, saving transcripts to `transcripts/` and recordings to `recordings/`.

## Requirements

- Python 3.10+
- Twilio account with a purchased phone number
- Anthropic API key
- Deepgram API key
- Cloudflare tunnel (cloudflared)

## Project Structure

```
├── main.py              # Flask server + call orchestration
├── bot/
│   ├── caller.py        # Twilio outbound call logic
│   ├── persona.py       # Patient persona + Claude brain
│   ├── tts.py           # Text to speech
│   └── stt.py           # Speech to text
├── analysis/
│   └── bug_finder.py    # Transcript analysis
├── recordings/          # MP3 call recordings
├── transcripts/         # Call transcripts
├── bug_report.md        # Identified bugs
└── ARCHITECTURE.md      # System design
```
