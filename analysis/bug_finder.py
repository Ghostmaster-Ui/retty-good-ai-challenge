import os
import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def analyze_transcript(transcript_path):
    with open(transcript_path, "r") as f:
        transcript = f.read()

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1000,
        system="You are a QA engineer analyzing a conversation between a patient and a medical office AI agent. Identify any bugs, quality issues, or unexpected behaviors in the agent's responses. Be specific about what went wrong and why it's a problem.",
        messages=[{"role": "user", "content": f"Analyze this call transcript for bugs:\n\n{transcript}"}]
    )
    return response.content[0].text

if __name__ == "__main__":
    transcripts_dir = "transcripts"
    for filename in sorted(os.listdir(transcripts_dir)):
        if filename.endswith(".txt"):
            print(f"\n{'='*50}")
            print(f"Analyzing {filename}...")
            print('='*50)
            result = analyze_transcript(os.path.join(transcripts_dir, filename))
            print(result)