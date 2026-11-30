from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Bonjour depuis le PaaS !</h1><p>Application deployee sur Render - TP Cloud EMSI</p>"