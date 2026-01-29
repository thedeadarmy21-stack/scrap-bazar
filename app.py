from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "scrapbazar_secret"


# ---------------- DATABASE CONNECTION ----------------
def get_db():
    return sqlite3.connect("scrap_bazar.db")


# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("home.html")


# ---------------- BOOKING PAGE ----------------
@app.route("/booking")
def booking():
    return render_template("booking.html")


# ---------------- BOOK PICKUP ----------------
@app.route("/book_pickup", methods=["POST"])
def book_pickup():
    username = request.form["username"]
    item = request.form["item"]
    quantity = request.form["quantity"]
    pickup_date = request.form["pickup_date"]
    address = request.form["address"]

    conn = get_db()
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            item TEXT,
            quantity TEXT,
            pickup_date TEXT,
            address TEXT,
            status TEXT
        )
    """)

    c.execute("""
        INSERT INTO bookings (username, item, quantity, pickup_date, address, status)
        VALUES (?, ?, ?, ?, ?, 'Pending')
    """, (username, item, quantity, pickup_date, address))

    conn.commit()
    conn.close()

    return redirect(f"/my_bookings/{username}")


# ---------------- USER BOOKINGS ----------------
@app.route("/my_bookings/<username>")
def my_bookings(username):
    conn = get_db()
    c = conn.cursor()

    c.execute("""
        SELECT item, quantity, pickup_date, address, status
        FROM bookings
        WHERE username = ?
    """, (username,))

    bookings = c.fetchall()
    conn.close()

    return render_template("user_bookings.html", bookings=bookings)


# ---------------- ADMIN LOGIN PAGE ----------------
@app.route("/admin")
def admin():
    return render_template("admin_login.html")


# ---------------- ADMIN LOGIN LOGIC ----------------
@app.route("/admin_login", methods=["POST"])
def admin_login():
    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "1234":
        session["admin"] = True
        return redirect("/dashboard")
    else:
        return "Invalid Admin Login"


# ---------------- ADMIN DASHBOARD ----------------
@app.route("/admin/bookings")
def admin_bookings():
    if not session.get("admin"):
        return redirect("/admin")

    conn = get_db()
    c = conn.cursor()

    c.execute("""
        SELECT id, username, item, quantity, pickup_date, address, status
        FROM bookings
        ORDER BY id DESC
    """)

    bookings = c.fetchall()
    conn.close()

    return render_template("admin_bookings.html", bookings=bookings)
@app.route("/update_status", methods=["POST"])
def update_status():
    if not session.get("admin"):
        return redirect("/admin")

    booking_id = request.form["booking_id"]
    status = request.form["status"]

    conn = get_db()
    c = conn.cursor()

    c.execute(
        "UPDATE bookings SET status=? WHERE id=?",
        (status, booking_id)
    )

    conn.commit()
    conn.close()

    return redirect("/admin/bookings")

@app.route("/dashboard")
def dashboard():
    if not session.get("admin"):
        return redirect("/admin")

    conn = get_db()
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM bookings")
    total_bookings = c.fetchone()[0]

    c.execute("SELECT item, COUNT(*) FROM bookings GROUP BY item")
    item_stats = c.fetchall()

    conn.close()

    return render_template(
        "admin_dashboard.html",
        total_bookings=total_bookings,
        item_stats=item_stats
    )


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)
