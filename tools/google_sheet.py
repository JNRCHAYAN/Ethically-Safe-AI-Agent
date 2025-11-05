
import os, csv, json
from pathlib import Path
from typing import Dict

import gspread
from google.oauth2.service_account import Credentials

OUT_DIR = Path("outputs")
OUT_DIR.mkdir(parents=True, exist_ok=True)
LOCAL_CSV = OUT_DIR / "complaints.csv"

SCOPE = ["https://www.googleapis.com/auth/spreadsheets"]

def _get_gspread_client():
    file_path = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE")
    raw_json = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON")
    if file_path and os.path.exists(file_path):
        creds = Credentials.from_service_account_file(file_path, scopes=SCOPE)
        return gspread.authorize(creds)
    if raw_json:
        info = json.loads(raw_json)
        creds = Credentials.from_service_account_info(info, scopes=SCOPE)
        return gspread.authorize(creds)
    return None

def log_ticket(ticket: Dict) -> Dict:
    sheet_id = os.getenv("GOOGLE_SHEET_ID")
    client = _get_gspread_client() if sheet_id else None

    row = [
        ticket.get("ticket_id",""),
        ticket.get("user_name",""),
        ticket.get("description",""),
        ticket.get("severity",""),
        ticket.get("assigned_agent",""),
        ticket.get("datetime",""),
    ]

    headers = ["Complaint ID","User Name","Complaint Description","Category","Assigned Agent","Date/Time"]

    if client and sheet_id:
        try:
            sh = client.open_by_key(sheet_id)
            ws = sh.sheet1
            existing = ws.get_all_values()
            if not existing:
                ws.append_row(headers)
            ws.append_row(row)
            return {"ok": True, "where": "google_sheets", "sheet_id": sheet_id}
        except Exception:
            pass

    write_headers = not LOCAL_CSV.exists()
    with open(LOCAL_CSV, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if write_headers:
            w.writerow(headers)
        w.writerow(row)
    return {"ok": True, "where": "csv", "path": str(LOCAL_CSV)}
