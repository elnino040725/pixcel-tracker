from flask import Flask, request, Response
from datetime import datetime, timedelta
import os

app = Flask(__name__)

PIXEL_GIF = bytes.fromhex(
    "47494638396101000100800000000000ffffff21f90401000000002c00000000010001000002024401003b"
)

LOG_FILE = "log.txt"
VN_OFFSET = timedelta(hours=7)

def log_visitor(tag="pixel"):
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    ip = ip.split(",")[0].strip()
    time = (datetime.utcnow() + VN_OFFSET).strftime("%Y-%m-%d %H:%M:%S")
    ua = request.headers.get("User-Agent", "Unknown")
    lang = request.headers.get("Accept-Language", "Unknown")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{time} | {ip} | {ua} | lang={lang} | {tag}\n")

@app.route("/pixel.gif")
def pixel():
    log_visitor("pixel")
    return Response(PIXEL_GIF, mimetype="image/gif")

@app.route("/logs")
def view_logs():
    if not os.path.exists(LOG_FILE):
        return "Chưa có log nào."
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        content = f.read()
    return Response(content, mimetype="text/plain")

@app.route("/")
def index():
    return "Server đang chạy OK."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
