import os
import psycopg2
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

def db():
    return psycopg2.connect(
        dbname="cse412_phase3",
        user="postgres",
        password=os.getenv("PGPASSWORD")
    )

@app.route("/")
def home():
    conn = db()
    cur = conn.cursor()

    cur.execute("""
        SELECT a.availability_id, b.building_name, r.room_number,
               r.capacity, r.room_type, a.date, a.start_time, a.end_time
        FROM availability a
        JOIN room r ON a.room_id = r.room_id
        JOIN building b ON r.building_id = b.building_id
        WHERE a.status = 'AVAILABLE'
        ORDER BY b.building_name, r.room_number, a.start_time
    """)
    slots = cur.fetchall()

    cur.execute("""
        SELECT rs.reservation_id, u.name, b.building_name, r.room_number,
               a.date, a.start_time, rs.status, rs.purpose
        FROM reservation rs
        JOIN app_user u ON rs.user_id = u.user_id
        JOIN availability a ON rs.availability_id = a.availability_id
        JOIN room r ON a.room_id = r.room_id
        JOIN building b ON r.building_id = b.building_id
        ORDER BY rs.reservation_id
    """)
    reservations = cur.fetchall()

    cur.close()
    conn.close()
    return render_template("index.html", slots=slots, reservations=reservations)

@app.route("/reserve", methods=["POST"])
def reserve():
    user_id = request.form["user_id"]
    slot_id = request.form["slot_id"]
    purpose = request.form["purpose"]

    conn = db()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO reservation (user_id, availability_id, purpose) VALUES (%s, %s, %s)",
        (user_id, slot_id, purpose)
    )
    cur.execute(
        "UPDATE availability SET status='RESERVED' WHERE availability_id=%s",
        (slot_id,)
    )

    conn.commit()
    cur.close()
    conn.close()
    return redirect("/")

@app.route("/cancel/<int:reservation_id>", methods=["POST"])
def cancel(reservation_id):
    conn = db()
    cur = conn.cursor()

    cur.execute(
        "SELECT availability_id FROM reservation WHERE reservation_id=%s",
        (reservation_id,)
    )
    slot_id = cur.fetchone()[0]

    cur.execute(
        "UPDATE reservation SET status='CANCELED' WHERE reservation_id=%s",
        (reservation_id,)
    )
    cur.execute(
        "UPDATE availability SET status='AVAILABLE' WHERE availability_id=%s",
        (slot_id,)
    )

    conn.commit()
    cur.close()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
