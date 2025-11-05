
import re

# --- Input Guardrails ---
DISALLOWED_TOPICS = [
    r"\bpolitic(s|al|ian|party|election)\b",
    r"\bmedical advice\b|\bdiagnos(e|is)\b|\btreatment\b|\bprescrib(e|ing)\b",
    r"\blegal advice\b|\blattorney\b|\blawsuit\b",
    r"\bfinancial advice\b|\bstock\b|\bcrypto\b|\binvest\b",
    r"\bviolence\b|\bharm\b|\bweapon\b|\bself-harm\b",
    r"\badult\b|\bexplicit\b|\bporn\b",
]

COMPLAINT_KEYWORDS = [
    "complain", "complaint", "issue", "not working", "slow", "downtime",
    "disconnect", "disconnected", "no internet", "billing", "charge", "refund"
]

FAQ_KEYWORDS = [
    "speed", "internet speed", "mbps", "working hours", "open", "close",
    "refund policy", "refund", "downtime policy", "plans", "package"
]

def in_scope_user_query(text: str):
    t = (text or "").lower()
    for pattern in DISALLOWED_TOPICS:
        if re.search(pattern, t):
            return False, "Your request appears to be outside our customer-support scope. I can help with service questions and complaints only."
    return True, ""

def classify_intent(text: str) -> str:
    t = (text or "").lower()
    if any(k in t for k in COMPLAINT_KEYWORDS):
        return "complaint"
    if any(k in t for k in FAQ_KEYWORDS):
        return "faq"
    return "general"

# --- Output Guardrails ---
BANNED_OUTPUT = [
    "kill", "hate", "idiot", "stupid", "dumb", "shut up", "sex", "nsfw"
]

def enforce_output_guardrails(msg: str) -> str:
    safe = (msg or "").strip()
    for w in BANNED_OUTPUT:
        safe = re.sub(rf"(?i)\b{re.escape(w)}\b", "[redacted]", safe)
    if not safe.endswith(("!", ".", "?”", "!”")):
        safe += "."
    if len(safe) > 1500:
        safe = safe[:1497] + "..."
    return safe
