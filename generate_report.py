
import os
import json
import sys
from datetime import datetime
import urllib.request


SAMPLE_EVENTS = [
    {"type": "CLICK",                  "user_id": "u001", "campaign_id": "camp_001", "timestamp": "2026-03-12 09:14:22"},
    {"type": "SUBMITTED_CREDENTIALS",  "user_id": "u001", "campaign_id": "camp_001", "timestamp": "2026-03-12 09:14:35"},
    {"type": "CLICK",                  "user_id": "u002", "campaign_id": "camp_001", "timestamp": "2026-03-12 09:31:07"},
    {"type": "CLICK",                  "user_id": "u004", "campaign_id": "camp_001", "timestamp": "2026-03-12 10:02:44"},
    {"type": "SUBMITTED_CREDENTIALS",  "user_id": "u004", "campaign_id": "camp_001", "timestamp": "2026-03-12 10:02:58"},
]

SAMPLE_CAMPAIGN = {
    "id": "camp_001",
    "name": "IT Security Alert - Password Reset",
    "created": "2026-03-12",
    "targets": [
        {"id": "u001", "name": "John Smith",   "department": "Finance"},
        {"id": "u002", "name": "Anna Davis",   "department": "HR"},
        {"id": "u003", "name": "Mark Wilson",  "department": "IT"},
        {"id": "u004", "name": "Sarah Brown",  "department": "Finance"},
        {"id": "u005", "name": "Tom Harris",   "department": "Management"},
    ]
}


def generate(campaign: dict, events: list, output: str = "reports/sample_report.html"):
    targets   = campaign["targets"]
    total     = len(targets)
    clicks    = len([e for e in events if e["type"] == "CLICK"])
    submitted = len([e for e in events if e["type"] == "SUBMITTED_CREDENTIALS"])
    safe      = total - len(set(e["user_id"] for e in events))

    click_rate = round((clicks / total) * 100) if total else 0
    sub_rate   = round((submitted / total) * 100) if total else 0

    
    clicked_ids   = {e["user_id"] for e in events if e["type"] == "CLICK"}
    submitted_ids = {e["user_id"] for e in events if e["type"] == "SUBMITTED_CREDENTIALS"}

    rows = ""
    for t in targets:
        if t["id"] in submitted_ids:
            status = '<span style="color:#d32f2f;font-weight:600">⚠ Submitted Credentials</span>'
            risk   = '<span style="color:#d32f2f">HIGH</span>'
        elif t["id"] in clicked_ids:
            status = '<span style="color:#e65100;font-weight:600">⚡ Clicked Link</span>'
            risk   = '<span style="color:#e65100">MEDIUM</span>'
        else:
            status = '<span style="color:#388e3c;font-weight:600">✓ No Interaction</span>'
            risk   = '<span style="color:#388e3c">LOW</span>'
        rows += f"<tr><td>{t['name']}</td><td>{t['department']}</td><td>{status}</td><td>{risk}</td></tr>"

    event_rows = ""
    for e in events:
        color = "#d32f2f" if e["type"] == "SUBMITTED_CREDENTIALS" else "#e65100"
        event_rows += f"<tr><td>{e['timestamp']}</td><td style='color:{color}'>{e['type']}</td><td>{e['user_id']}</td></tr>"

    html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"/>
<title>Campaign Report — {campaign['name']}</title>
<style>
  body {{ font-family:'Segoe UI',Arial,sans-serif; background:#f5f5f5; margin:0; padding:0; color:#333; }}
  header {{ background:#1a237e; color:#fff; padding:28px 40px; }}
  header h1 {{ font-size:22px; margin-bottom:4px; }}
  header p {{ font-size:13px; opacity:0.7; }}
  .warn {{ background:#fff3e0; border-left:4px solid #ff9800; padding:12px 20px; margin:20px 40px; font-size:13px; color:#e65100; }}
  .container {{ padding:28px 40px; }}
  .summary {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(140px,1fr)); gap:16px; margin-bottom:32px; }}
  .card {{ background:#fff; border:1px solid #e0e0e0; padding:20px; text-align:center; }}
  .card .num {{ font-size:40px; font-weight:700; line-height:1; }}
  .card .label {{ font-size:11px; color:#888; letter-spacing:1px; margin-top:4px; }}
  .c-red {{ color:#d32f2f; }} .c-orange {{ color:#e65100; }} .c-green {{ color:#388e3c; }} .c-blue {{ color:#1565c0; }}
  .panel {{ background:#fff; border:1px solid #e0e0e0; padding:24px; margin-bottom:24px; }}
  .panel h2 {{ font-size:14px; color:#555; letter-spacing:2px; text-transform:uppercase; margin-bottom:16px; padding-bottom:10px; border-bottom:1px solid #eee; }}
  table {{ width:100%; border-collapse:collapse; font-size:13px; }}
  th {{ text-align:left; padding:10px 12px; background:#f9f9f9; color:#555; font-size:11px; letter-spacing:1px; border-bottom:1px solid #eee; }}
  td {{ padding:10px 12px; border-bottom:1px solid #f5f5f5; }}
  tr:hover td {{ background:#fafafa; }}
  footer {{ text-align:center; padding:20px; font-size:11px; color:#bbb; }}
</style></head><body>
<header>
  <h1>📊 Phishing Awareness Campaign Report</h1>
  <p>{campaign['name']} &nbsp;|&nbsp; Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
</header>
<div class="warn">⚠ This report is confidential and intended for authorized security personnel only.</div>
<div class="container">
  <div class="summary">
    <div class="card"><div class="num c-blue">{total}</div><div class="label">TARGETS</div></div>
    <div class="card"><div class="num c-orange">{clicks}</div><div class="label">CLICKED ({click_rate}%)</div></div>
    <div class="card"><div class="num c-red">{submitted}</div><div class="label">SUBMITTED ({sub_rate}%)</div></div>
    <div class="card"><div class="num c-green">{safe}</div><div class="label">NO INTERACTION</div></div>
  </div>
  <div class="panel">
    <h2>Target Results</h2>
    <table><tr><th>NAME</th><th>DEPARTMENT</th><th>STATUS</th><th>RISK</th></tr>{rows}</table>
  </div>
  <div class="panel">
    <h2>Event Timeline</h2>
    <table><tr><th>TIMESTAMP</th><th>EVENT</th><th>USER ID</th></tr>{event_rows}</table>
  </div>
</div>
<footer>Phishing Awareness Training Tool &nbsp;|&nbsp; github.com/Toshi-hub834</footer>
</body></html>"""

    os.makedirs("reports", exist_ok=True)
    with open(output, "w") as f:
        f.write(html)
    print(f"[+] Report saved to {output}")


if __name__ == "__main__":
    import sys

    if "--live" in sys.argv:
        
        try:
            with urllib.request.urlopen("http://127.0.0.1:5000/events") as r:
                data = json.loads(r.read())
            events  = data["events"]
            campaign = data["campaign"]
            print(f"[+] Pulled {len(events)} live events from server")
        except Exception as e:
            print(f"[!] Could not connect to server: {e}")
            print("[!] Make sure server.py is running")
            sys.exit(1)
    else:
        events   = SAMPLE_EVENTS
        campaign = SAMPLE_CAMPAIGN

    generate(campaign, events)
    import subprocess
    subprocess.run(["open", "reports/sample_report.html"])