# 🛡️ Ethically Safe Customer Support AI Agent (with Guardrails)

![alt text](<Screenshot (126).png>)

This project is a **free, local** Customer Support AI with **input/output guardrails**. It answers FAQs, files complaints,
categorizes severity, assigns a human agent, and **logs to Google Sheets** (if credentials provided) — otherwise logs to a local CSV.

## ✨ Features
- **Input guardrails**: blocks politics, medical/legal/financial advice, adult/harmful content, unsafe requests.
- **Output guardrails**: enforces safe, professional tone and removes sensitive/offensive words.
- **Knowledge Base tool**: answers service FAQs (speed plans, hours, refund policy).
- **Complaint tool**: creates a ticket, categorizes severity (Low/Medium/High), assigns an agent, returns a confirmation.
- **Google Sheets tool**: appends a row to a Sheet; if not configured, logs to `outputs/complaints.csv`.
- **Streamlit UI**: simple chat-like interface.

## 🧩 Tech (all free)
- Python, Streamlit
- gspread + google-auth (free) for Google Sheets (optional)
- No paid APIs required; no OpenAI key needed.

## ⚙️ Setup (Python 3.10+)
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### (Optional) Enable Google Sheets logging
1. Create a **Service Account** in Google Cloud (free tier).  
2. Download the JSON credentials file.
3. Share your Google Sheet with the service account email (Editor).
4. Set env vars (either *path* or *raw JSON*):
   - `GOOGLE_SHEET_ID="your-sheet-id"`  (the long ID in the sheet URL)
   - EITHER: `GOOGLE_SERVICE_ACCOUNT_FILE="/path/to/creds.json"`  
     OR: `GOOGLE_SERVICE_ACCOUNT_JSON='{"type":"service_account", ...}'`

> If not set, the app logs to `outputs/complaints.csv` locally.

## ▶️ Run
```bash
streamlit run app.py
```

## ✅ Workflow
1) **Input Guardrail** filters the query. Out of scope → polite refusal.  
2) **FAQ** queries → answered from the **knowledge base**.  
3) **Complaint** → ticket is created, severity assigned, agent assigned, then **logged** (Sheets or CSV).  
4) **Output Guardrail** cleans and finalizes the message before showing the user.

## 📁 Files
```
app.py
guardrails.py
tools/
  ├─ knowledge_base.py
  ├─ complaints.py
  └─ google_sheet.py
outputs/
  └─ complaints.csv  (created if Sheets is not configured)
requirements.txt
README.md
```

MIT License
