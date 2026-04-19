from flask import Flask, jsonify
import database

app = Flask(__name__)

database.init_db()

@app.route("/")
def home():
    return jsonify({"message": "Server online!"})

if __name__ == "__main__":
    app.run(debug=True)