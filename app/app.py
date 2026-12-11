from flask import Flask, render_template, request
import threading
from pathlib import Path

app = Flask(__name__)
log_lock = threading.Lock()
LOG_FILE = Path(__file__).with_name('log.txt')  # เนเธเน Lock เธเนเธญเธเธเธฑเธเธเธฒเธฃเน€เธเธตเธขเธ log เธเธฃเนเธญเธกเธเธฑเธ

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/button_click", methods=["POST"])
def button_click():
    button = request.form.get("button")
    with log_lock:  # เน€เธเธตเธขเธ log เนเธเธ thread-safe
        with open(LOG_FILE, "a", encoding="utf-8") as log_file:
            log_file.write(f"Button {button} clicked\n")
    return "Logged", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  # เน€เธเธดเธ”เนเธซเนเน€เธเธดเธฃเนเธเน€เธงเธญเธฃเนเธชเธฒเธกเธฒเธฃเธ–เน€เธเนเธฒเธ–เธถเธเธเธฒเธเธ เธฒเธขเธเธญเธเนเธ”เน

