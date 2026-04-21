# Playwright MCP Demo

A demo project showcasing browser automation with Playwright MCP (Model Context Protocol) and Claude Code. It features a conference registration form backed by a Python server and SQLite database.

## What's Inside

- `signup-form.html` — DevConf 2026 registration form with fields for name, email, company, role, dietary requirements, and newsletter opt-in
- `server.py` — Python HTTP server that serves the form, handles POST submissions to `/register`, and stores data in SQLite
- `registrations.db` — SQLite database where form submissions are persisted

## Quick Start

```bash
# Clone the repo
git clone https://github.com/fnusatvik07/playwright-mcp-demo.git
cd playwright-mcp-demo

# Start the server
python3 server.py
```

The server runs on `http://localhost:8000`. Two routes are available:

- `/` or `/signup-form.html` — the registration form
- `/registrations` — table view of all submitted registrations

## How It Works

1. User fills out the registration form in the browser
2. On submit, the form sends a JSON POST request to `/register`
3. `server.py` inserts the data into `registrations.db` (SQLite)
4. The `/registrations` page queries the DB and renders an HTML table

## Playwright MCP Integration

This project was built and tested using Claude Code with Playwright MCP, which allows an AI agent to:

- Navigate to the form in a real browser
- Fill in all fields and submit
- Verify data was persisted in the SQLite database
- Browse the `/registrations` page to confirm end-to-end sync

## Requirements

- Python 3.8+
- No external dependencies (uses only stdlib: `http.server`, `sqlite3`, `json`)
