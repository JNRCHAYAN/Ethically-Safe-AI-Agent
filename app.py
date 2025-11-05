
import streamlit as st
from guardrails import in_scope_user_query, classify_intent, enforce_output_guardrails
from tools.knowledge_base import answer_from_kb
from tools.complaints import create_ticket
from tools.google_sheet import log_ticket

st.set_page_config(page_title="Ethically Safe Support Agent", page_icon="🛡️", layout="centered")
st.title("🛡️ Ethically Safe Customer Support Agent")

with st.expander("About this demo"):
    st.write("Focus: ethical input/output guardrails, FAQ tool, complaint tool, and Google Sheets logging (or CSV fallback). All free.")

name = st.text_input("Your name", placeholder="e.g., Alex")
user_msg = st.text_area("How can we help?", placeholder="Ask a service question or describe your issue...", height=140)
run = st.button("Submit", type="primary")

if run:
    ok, reason = in_scope_user_query(user_msg or "")
    if not ok:
        resp = f"Thanks for reaching out. {reason} If you have a question about our internet plans, working hours, or need to report a service issue, I’m here to help."
        st.warning(enforce_output_guardrails(resp))
        st.stop()

    intent = classify_intent(user_msg or "")

    if intent == "faq":
        ans = answer_from_kb(user_msg) or "Thanks for your question. Based on our current policy, please contact support for more details."
        st.success(enforce_output_guardrails(ans))

    elif intent == "complaint":
        t = create_ticket(name, user_msg)
        log_res = log_ticket(t)
        where = "Google Sheets" if log_res.get("where") == "google_sheets" else "our secure log"
        resp = (f"Your complaint has been logged as **{t['severity']}** priority. "
                f"Agent **{t['assigned_agent']}** will follow up shortly. "
                f"Ticket ID: **{t['ticket_id']}**. (Stored in {where}.)")
        st.success(enforce_output_guardrails(resp))

        with st.expander("Ticket details"):
            st.json(t)

    else:
        reply = ("Thanks for contacting support. "
                 "I can help with service questions (plans, hours, refunds) or log a complaint if you're facing issues.")
        st.info(enforce_output_guardrails(reply))
