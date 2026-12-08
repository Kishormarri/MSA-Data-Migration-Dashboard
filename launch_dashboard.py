"""
================================================================================
  MSA DATA MIGRATION DASHBOARD — LOCAL LAUNCHER
  Starts the File Watcher Bridge (port 5002) + Static HTTP server (port 5003)
  and opens the MSA Cross-Cycle Summary in your default browser.
  
  Run: python launch_dashboard.py
================================================================================
"""
import subprocess
import sys
import os
import time
import webbrowser
import urllib.request
import threading
import http.server

BRIDGE_PORT   = 5002
STATIC_PORT   = 5003
BRIDGE_PING   = f"http://localhost:{BRIDGE_PORT}/ping"
DASHBOARD     = "MSA_CrossCycle_Summary.html"
BRIDGE_SCRIPT = "file_watcher_bridge.py"
WORK_DIR      = os.path.dirname(os.path.abspath(__file__))

print("=" * 64)
print("  MSA Data Migration Dashboard — Local Launcher")
print("=" * 64)

# ── 1. Start bridge server ────────────────────────────────────────
print(f"\n[1/3] Starting File Watcher Bridge on port {BRIDGE_PORT}...")
try:
    subprocess.Popen(
        ["powershell", "-NoExit", "-Command",
         f"cd '{WORK_DIR}'; $env:PYTHONIOENCODING='utf-8'; python {BRIDGE_SCRIPT}"],
        creationflags=subprocess.CREATE_NEW_CONSOLE
    )
    print("      Bridge launched in new window.")
except Exception as e:
    print(f"      Could not launch bridge: {e}")
    print(f"      Run manually: python {BRIDGE_SCRIPT}")

# ── 2. Start static HTTP server for dashboard files ───────────────
print(f"\n[2/3] Starting static HTTP server on port {STATIC_PORT}...")
os.chdir(WORK_DIR)

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args): pass

def _run_static():
    server = http.server.HTTPServer(("127.0.0.1", STATIC_PORT), QuietHandler)
    server.serve_forever()

t = threading.Thread(target=_run_static, daemon=True)
t.start()
print(f"      Static server running at http://localhost:{STATIC_PORT}/")

# ── 3. Wait for server & launch browser ───────────────────────────
print(f"\n[3/3] Opening dashboard in browser...")
time.sleep(1)
url = f"http://localhost:{STATIC_PORT}/{DASHBOARD}"
print(f"      Dashboard URL: {url}")
webbrowser.open(url)
print("\n[OK] Dashboard is running. Press Ctrl+C to stop.")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nShutting down launcher.")
