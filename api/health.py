import json
import os
from http.server import BaseHTTPRequestHandler


class handler(BaseHTTPRequestHandler):
    """Small Vercel Python function used by the game status indicator."""

    def do_GET(self):
        game_name = os.environ.get("GAME_NAME", "Memory Match")
        body = json.dumps({"status": "ok", "message": f"{game_name} service online"})
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))
