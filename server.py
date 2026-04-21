#!/usr/bin/env python3
"""Tiny server — serves the signup form and stores registrations in SQLite."""

import json
import sqlite3
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "registrations.db")
PORT = 8000

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            company TEXT,
            role TEXT,
            diet TEXT,
            newsletter TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path).path

        if path == "/":
            self.path = "/signup-form.html"
            return super().do_GET()

        if path == "/registrations":
            conn = sqlite3.connect(DB_PATH)
            conn.row_factory = sqlite3.Row
            rows = conn.execute("SELECT * FROM registrations ORDER BY id DESC").fetchall()
            conn.close()

            html = """<!DOCTYPE html>
<html><head>
<meta charset="UTF-8">
<title>Registrations</title>
<style>
  body { font-family: system-ui, sans-serif; background: #f5f3f0; padding: 40px; color: #2c2a28; }
  h1 { font-size: 24px; margin-bottom: 4px; }
  .count { color: #8a857d; margin-bottom: 24px; font-size: 14px; }
  table { width: 100%; border-collapse: collapse; background: #fff; border-radius: 10px; overflow: hidden; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }
  th { background: #2c2a28; color: #fff; text-align: left; padding: 12px 16px; font-size: 12px; text-transform: uppercase; letter-spacing: 0.05em; }
  td { padding: 12px 16px; border-bottom: 1px solid #e2dfd9; font-size: 14px; }
  tr:last-child td { border-bottom: none; }
  tr:hover td { background: #faf9f7; }
  .empty { text-align: center; padding: 60px; color: #8a857d; }
  a { color: #c47d15; text-decoration: none; }
  a:hover { text-decoration: underline; }
  .nav { margin-bottom: 24px; font-size: 14px; }
</style>
</head><body>
<div class="nav"><a href="/">&larr; Back to form</a></div>
<h1>Registrations</h1>
<p class="count">""" + str(len(rows)) + """ total</p>"""

            if rows:
                html += "<table><tr><th>#</th><th>Name</th><th>Email</th><th>Company</th><th>Role</th><th>Diet</th><th>Newsletter</th><th>Date</th></tr>"
                for r in rows:
                    html += f"<tr><td>{r['id']}</td><td>{r['name']}</td><td>{r['email']}</td><td>{r['company']}</td><td>{r['role']}</td><td>{r['diet']}</td><td>{r['newsletter']}</td><td>{r['created_at']}</td></tr>"
                html += "</table>"
            else:
                html += '<div class="empty">No registrations yet.</div>'

            html += "</body></html>"

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(html.encode())
            return

        return super().do_GET()

    def do_POST(self):
        if urlparse(self.path).path == "/register":
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length))

            conn = sqlite3.connect(DB_PATH)
            conn.execute(
                "INSERT INTO registrations (name, email, company, role, diet, newsletter, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (body.get("name"), body.get("email"), body.get("company"),
                 body.get("role"), body.get("diet"), body.get("newsletter"),
                 datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            )
            conn.commit()
            conn.close()

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"status":"ok"}')
            return

        self.send_response(404)
        self.end_headers()

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    init_db()
    print(f"\n  Form:          http://localhost:{PORT}")
    print(f"  Registrations: http://localhost:{PORT}/registrations\n")
    HTTPServer(("", PORT), Handler).serve_forever()
