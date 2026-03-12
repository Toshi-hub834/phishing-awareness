
import json
import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)


events = []


def load_campaign(campaign_id: str) -> dict:
    path = f"campaigns/{campaign_id}.json"
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {}


def log_event(event_type: str, user_id: str, campaign_id: str, ip: str):
    events.append({
        "type":        event_type,
        "user_id":     user_id,
        "campaign_id": campaign_id,
        "ip":          ip,
        "timestamp":   datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    print(f"[{event_type}] user={user_id} campaign={campaign_id} ip={ip}")




@app.route("/")
def index():
    """Campaign overview — for demo purposes."""
    campaign = load_campaign("sample_campaign")
    return render_template("email_preview.html", campaign=campaign)


@app.route("/phish/<campaign_id>/<user_id>")
def phish(campaign_id: str, user_id: str):
    """Fake login page — logs click event."""
    log_event("CLICK", user_id, campaign_id, request.remote_addr)
    return render_template("fake_login.html", user_id=user_id, campaign_id=campaign_id)


@app.route("/submit/<user_id>/<campaign_id>", methods=["POST"])
def submit(user_id: str, campaign_id: str):
    """Credential submission — logs event, redirects to awareness page."""
    log_event("SUBMITTED_CREDENTIALS", user_id, campaign_id, request.remote_addr)
    return redirect(url_for("awareness", campaign_id=campaign_id, user_id=user_id))


@app.route("/awareness/<campaign_id>/<user_id>")
def awareness(campaign_id: str, user_id: str):
    """Awareness page shown after credential submission."""
    return render_template("awareness.html", campaign_id=campaign_id, user_id=user_id)


@app.route("/results")
def results():
    """Live results endpoint — returns event log as JSON."""
    return {"events": events, "total": len(events)}

@app.route("/dashboard")
def dashboard():
    """Generates and serves live HTML report directly in browser."""
    from generate_report import generate, SAMPLE_CAMPAIGN
    campaign = load_campaign("sample_campaign") or SAMPLE_CAMPAIGN
    generate(campaign, events, output="reports/live_report.html")
    with open("reports/live_report.html") as f:
        return f.read()


@app.route("/report")
def report():
    """Basic live stats for demo."""
    clicks    = sum(1 for e in events if e["type"] == "CLICK")
    submitted = sum(1 for e in events if e["type"] == "SUBMITTED_CREDENTIALS")
    campaign  = load_campaign("sample_campaign")
    total     = len(campaign.get("targets", []))
    return {
        "campaign":         campaign.get("name", "N/A"),
        "total_targets":    total,
        "clicked":          clicks,
        "submitted":        submitted,
        "click_rate":       f"{round((clicks/total)*100)}%" if total else "0%",
        "submission_rate":  f"{round((submitted/total)*100)}%" if total else "0%",
    }

@app.route("/events")
def get_events():
    """Returns all events + campaign data for report generator."""
    campaign = load_campaign("sample_campaign")
    return {"events": events, "campaign": campaign}

if __name__ == "__main__":
    print("\n[*] Phishing Awareness Training Server")
    print("[*] For authorized security awareness use only")
    print("[*] Running on http://127.0.0.1:5000\n")
    app.run(debug=True, port=5000)

