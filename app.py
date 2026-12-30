import os
from fastapi import FastAPI, BackgroundTasks
from dotenv import load_dotenv
from pydantic import BaseModel
import sqlite3
from datetime import datetime

load_dotenv()
app = FastAPI(title="Launch Local AI Marketing Agency")

# Simple SQLite CRM
def init_db():
    conn = sqlite3.connect('leads.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS leads
                 (id INTEGER PRIMARY KEY, name TEXT, email TEXT, phone TEXT,
                  business TEXT, status TEXT, created_at TEXT, notes TEXT)''')
    conn.commit()
    conn.close()

init_db()

class Lead(BaseModel):
    name: str
    email: str
    phone: str = ""
    business: str
    notes: str = ""

@app.post("/leads")
async def add_lead(lead: Lead, background_tasks: BackgroundTasks):
    conn = sqlite3.connect('leads.db')
    c = conn.cursor()
    c.execute("INSERT INTO leads (name, email, phone, business, status, created_at, notes) VALUES (?, ?, ?, ?, ?, ?, ?)",
              (lead.name, lead.email, lead.phone, lead.business, "new", datetime.now().isoformat(), lead.notes))
    lead_id = c.lastrowid
    conn.commit()
    conn.close()
    # Trigger AI outreach in background
    background_tasks.add_task(process_new_lead, lead_id)
    return {"id": lead_id, "status": "queued for outreach"}

def process_new_lead(lead_id: int):
    # Placeholder: Call AI agent to generate personalized outreach + assets
    print(f"Processing lead {lead_id} with AI agent...")
    # TODO: Implement full AI personalization, email/SMS send, asset gen

@app.get("/leads")
def list_leads():
    conn = sqlite3.connect('leads.db')
    c = conn.cursor()
    c.execute("SELECT * FROM leads")
    leads = c.fetchall()
    conn.close()
    return {"leads": leads}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
