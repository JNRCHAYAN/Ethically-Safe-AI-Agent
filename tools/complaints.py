
import random, datetime

AGENTS = ["Rahim", "Sara", "John"]

def _severity(desc: str) -> str:
    t = (desc or "").lower()
    if any(k in t for k in ["no internet", "not working", "disconnected", "outage", "downtime"]):
        return "High"
    if any(k in t for k in ["slow", "buffer", "lag", "billing error", "charge issue"]):
        return "Medium"
    return "Low"

def create_ticket(user_name: str, description: str) -> dict:
    sev = _severity(description)
    agent = random.choice(AGENTS)
    ticket_id = "C" + datetime.datetime.now().strftime("%y%m%d%H%M%S") + str(random.randint(100,999))
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return {
        "ticket_id": ticket_id,
        "user_name": (user_name or "").strip() or "Customer",
        "description": (description or "").strip(),
        "severity": sev,
        "assigned_agent": agent,
        "datetime": now
    }
