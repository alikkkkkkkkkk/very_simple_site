from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.get("/")
def home():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template("index.html", now=now)

@app.get("/ping")
def ping():
    return "pong"

if __name__ == "__main__":
    app.run()
