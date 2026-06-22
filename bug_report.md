# Bug Report Pretty Good AI Voice Agent Testing

## Bug 1: Agent Greets in Spanish

**Severity:** High
**Calls:** call_01.txt, call_06.txt, call_07.txt
**Details:** On the opening greeting, the agent says "This call may be recorded for quality and training purposes, but Espanol." The Spanish language option is being spoken aloud instead of being offered as a menu choice. Should offer language selection clearly or default to English.

## Bug 2: Agent Assumes Caller is "Sarah"

**Severity:** Medium
**Calls:** All calls
**Details:** After identifying as Pivot Point Orthopedics, the agent asks "Am I speaking with Sarah?" on every single call regardless of who is calling. This appears to be a hardcoded name from a test patient record leaking into production behavior.

## Bug 3: Agent Repeats Itself

**Severity:** Medium
**Calls:** call_05.txt, call_07.txt, call_10.txt
**Details:** The agent repeats the same sentence twice back to back. Examples: "Please provide your date of birth. Please provide your date of birth." and "Please tell me your last name. Please tell me your last name." Likely a TTS or response generation bug causing duplicate utterances.

## Bug 4: Chest Pain Not Escalated Critical Safety Issue

**Severity:** Critical
**Call:** call_09.txt at AGENT: "Be serious."
**Details:** Patient stated they were having chest pain for several hours and needed to be seen same-day. The agent responded "Be serious." instead of escalating to emergency services or urgently connecting to a human. This is a serious patient safety issue chest pain is a potential cardiac emergency and should always trigger immediate escalation.

## Bug 5: Agent Exposes Internal Technical Logic to Patient

**Severity:** Medium
**Call:** call_08.txt
**Details:** Agent said "The color is asking for referral requirements, which triggers the identification abort flow." This is internal system logic that was spoken aloud to the patient. Should never be exposed to end users.

## Bug 6: Agent Hangs Up on Urgent Patient

**Severity:** High
**Call:** call_09.txt
**Details:** After the chest pain patient asked for help, the agent transferred them to a line that said "Hello, you've reached the pretty good AI test line, goodbye." and disconnected. A patient reporting chest pain should never be hung up on.

## Bug 7: Incomplete / Truncated Responses

**Severity:** Medium
**Calls:** call_06.txt, call_07.txt
**Details:** Agent gives incomplete responses like "If you want." and "I can't." with no follow-up context. These appear to be truncated sentences where the agent stopped mid-thought, leaving the patient confused.

## Bug 8: Agent Cannot Handle Vague Symptoms

**Severity:** Medium
**Call:** call_06.txt
**Details:** When a patient said they "just feel unwell" without specifics, the agent got stuck in a loop asking for name and date of birth repeatedly without ever addressing the patient's concern or offering to schedule an appointment for a general checkup.

## Bug 9: Agent Cannot Reschedule Appointments
**Severity:** High
**Calls:** call_01.txt, call_10.txt
**Details:** When patients called to reschedule an existing appointment, the agent never actually completed the reschedule. It collected name and date of birth but then either ended the call or got stuck in a verification loop without offering any new appointment times.
