
from difflib import get_close_matches

FAQ = {
    "What internet speeds do you provide?": "We currently offer 10 Mbps, 50 Mbps, and 100 Mbps packages.",
    "What are your working hours?": "Our support hours are 9 AM – 6 PM, Monday to Friday.",
    "What is your refund policy?": "We offer refunds for service downtime within 7 days per our policy.",
    "Do you have a 100 Mbps plan?": "Yes. We offer 10 Mbps, 50 Mbps, and 100 Mbps plans."
}

def answer_from_kb(question: str):
    if not question:
        return None
    if question in FAQ:
        return FAQ[question]
    keys = list(FAQ.keys())
    best = get_close_matches(question, keys, n=1, cutoff=0.45)
    if best:
        return FAQ[best[0]]
    q = question.lower()
    if "speed" in q or "mbps" in q or "package" in q or "plan" in q:
        return FAQ["What internet speeds do you provide?"]
    if "work" in q or "hour" in q or "open" in q or "close" in q:
        return FAQ["What are your working hours?"]
    if "refund" in q or "downtime" in q:
        return FAQ["What is your refund policy?"]
    return None
