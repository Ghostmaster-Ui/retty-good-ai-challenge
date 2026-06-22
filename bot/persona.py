import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SCENARIOS = [
    "You are calling to reschedule an existing appointment. Your original appointment was for Tuesday at 2pm.",
    "You are calling to request a medication refill for lisinopril 10mg.",
    "You are calling to ask about office hours and whether they accept Blue Cross insurance.",
    "You are calling to cancel an appointment and are upset because you've been waiting 3 weeks.",
    "You are calling to schedule an appointment but keep changing your mind about available times.",
    "You are calling with a very vague complaint - you just say you feel unwell and need to see someone.",
    "You are calling to ask if a specific doctor, Dr. Smith, is available.",
    "You are calling and you keep interrupting the agent mid-sentence with new questions.",
    "You are calling to schedule an urgent same-day appointment for chest pain.",
]

SYSTEM_PROMPT_TEMPLATE = """You are a patient calling a medical office AI assistant.
You are testing the system by having realistic conversations.
Keep responses short (1-2 sentences max) like a real phone caller.
Sound natural, not robotic. Stay in character as a patient.
Current scenario: {scenario}"""

def get_patient_response(conversation_history, scenario_index=0):
    scenario = SCENARIOS[scenario_index % len(SCENARIOS)]
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=150,
        system=SYSTEM_PROMPT_TEMPLATE.format(scenario=scenario),
        messages=conversation_history
    )
    return response.content[0].text