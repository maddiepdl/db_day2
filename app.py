from flask import Flask, jsonify, request
from psycopg2.extras import RealDictCursor
import database

app = Flask(__name__)

database.init_db() 

@app.route("/")
def home():
    return jsonify({"message": "server online!"}), 200

@app.route("/get_persons")    # fetch my persons table data & return JSON
def get_persons():

    conn = database.get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("""     
        select * from persons    
    """)

    rows = cur.fetchall()
    
    cur.close()     # important to close cursor & connection
    conn.close()

    return jsonify(rows)

@app.route("/add_person", methods=["POST"])
def add_person():

    data = request.get_json()

    conn = database.get_connection()
    cur = conn.cursor()

    # %s required for psycopg2
    cur.execute("""
        insert into persons
            (first_name, last_name, address, age)
        values
            (%s, %s, %s, %s)
    """, (data["first_name"], data["last_name"], data["address"], data["age"]))

    conn.commit()

    cur.close()
    conn.close()

    return jsonify({"message": "Person created!"}), 201

if __name__ == "__main__":
    app.run(debug=True)