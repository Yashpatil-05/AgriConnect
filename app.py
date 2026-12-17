import os
from flask import Flask
from extension import db
from models import Farmer, Product

app = Flask(__name__)

os.makedirs(app.instance_path, exist_ok=True)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///agriconnect.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

print("DATABASE URI:", app.config.get("SQLALCHEMY_DATABASE_URI"))

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return"""
    <h1>Welcome to AgriConnect!</h1>
    <p>Database Connected Successfully.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)