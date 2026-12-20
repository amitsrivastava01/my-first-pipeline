from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Goodbye from my first pipeline!"

@app.route("/health")
def health():
    return {"status": "ok"}