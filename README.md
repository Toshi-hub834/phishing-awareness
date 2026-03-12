# Phishing Awareness Training Platform

A lightweight, self-contained phishing simulation platform built in Python and Flask for security awareness training programs. Designed to help organizations measure and reduce phishing susceptibility through controlled, authorized simulations.

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square)
![Flask](https://img.shields.io/badge/Flask-2.3+-green?style=flat-square)
![Security](https://img.shields.io/badge/Focus-Security%20Awareness-red?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

> ⚠ **Legal Disclaimer:** This tool is for authorized security awareness training only. Only use on systems and users you have explicit written authorization to test. Unauthorized use is illegal and unethical.

---

## Features

- **Realistic phishing email templates** — Microsoft 365 password expiry lure with urgency triggers
- **Fake login pages** — convincing credential harvesting page for training purposes
- **Click & submission tracking** — logs every interaction with timestamp and IP
- **Live HTML dashboard** — auto-generates campaign report on every page refresh
- **Awareness redirect** — educates users immediately after they fall for the simulation
- **Campaign reporting** — per-user risk levels, event timeline, click and submission rates
- **Zero database required** — runs entirely in memory, no setup needed

---

## How It Works
```
Simulated Email → Fake Login Page → Credential Submission → Awareness Page
                                          ↓
                                    Event Logged
                                          ↓
                                  Live Dashboard
```

1. Target receives simulated phishing email
2. Clicks the link → lands on fake Microsoft 365 login page
3. Submits credentials → event is logged → redirected to awareness page
4. Security team views live dashboard to see who clicked and who submitted

---

## Project Structure
```
phishing-awareness/
├── server.py                    # Flask server — routes, tracking, live dashboard
├── generate_report.py           # Standalone HTML report generator
├── requirements.txt
├── README.md
├── templates/
│   ├── email_preview.html       # Simulated phishing email
│   ├── fake_login.html          # Fake Microsoft 365 login page
│   └── awareness.html           # Post-click education page
├── campaigns/
│   └── sample_campaign.json     # Campaign config and target list
└── reports/
    └── sample_report.html       # Pre-generated example report
```

---

## Quick Start

**Install dependencies:**
```bash
pip install flask
```

**Run the server:**
```bash
python3 server.py
```

**Open in browser:**

| URL | Description |
|---|---|
| `http://127.0.0.1:5000/` | Phishing email preview |
| `http://127.0.0.1:5000/phish/camp_001/u001` | Fake login page |
| `http://127.0.0.1:5000/awareness/camp_001/u001` | Awareness page |
| `http://127.0.0.1:5000/dashboard` | Live campaign dashboard |
| `http://127.0.0.1:5000/report` | Live stats as JSON |
| `http://127.0.0.1:5000/results` | Raw event log as JSON |

**Generate standalone report:**
```bash
# Sample data
python3 generate_report.py

# Live data from running server
python3 generate_report.py --live
```

---

## Campaign Configuration

Edit `campaigns/sample_campaign.json` to define your targets:
```json
{
  "id": "camp_001",
  "name": "IT Security Alert - Password Reset",
  "template": "office365",
  "target_department": "All Staff",
  "targets": [
    {"id": "u001", "name": "John Smith", "email": "john@company.com", "department": "Finance"}
  ]
}
```

---

## Sample Dashboard

The live dashboard at `/dashboard` shows:
- Total targets, click rate, submission rate
- Per-user risk classification (HIGH / MEDIUM / LOW)
- Full event timeline with timestamps
- Department breakdown

---

## Real-World Deployment

To deploy in a real organization:
- Replace in-memory event store with a database (SQLite or PostgreSQL)
- Add authentication to the `/dashboard` and `/results` endpoints
- Set up email delivery via SMTP to send the phishing emails automatically
- Run behind a reverse proxy (Nginx) with HTTPS
- Get written authorization before running any campaign

---

## Requirements

- Python 3.9+
- Flask 2.3+

---

## Author

**George Skhirtladze** — IT Specialist & Security Analyst  
[GitHub](https://github.com/Toshi-hub834) · [LinkedIn](https://www.linkedin.com/in/george-skhirtladze-04b726272) · [Portfolio](https://toshi-hub834.github.io)