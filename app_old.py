from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime, date

app = Flask(__name__)
app.secret_key = "neodiner_secret_key_2026"

bookings = []


@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("index.html")


@app.route("/book", methods=["POST"])
def book_table():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    date_str = request.form.get("date", "")
    time = request.form.get("time", "")
    table = request.form.get("table", "")
    adults = int(request.form.get("adults", 0))
    youth = int(request.form.get("youth", 0))
    children = int(request.form.get("children", 0))
    special_requests = request.form.get("special_requests", "").strip()

    if not all([name, email, date_str, time, table]):
        flash("Please fill in all fields, including table selection!", "error")
        return redirect(url_for("index"))

    total_guests = adults + youth + children
    if total_guests < 1:
        flash("You must book for at least 1 guest!", "error")
        return redirect(url_for("index"))

    try:
        booking_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        if booking_date < date.today():
            flash("You cannot book a table in the past!", "error")
            return redirect(url_for("index"))
    except ValueError:
        flash("Invalid date!", "error")
        return redirect(url_for("index"))

    # Save booking
    booking = {
        "id": len(bookings) + 1,
        "name": name,
        "email": email,
        "phone": phone,
        "date": date_str,
        "time": time,
        "table": table,
        "adults": adults,
        "youth": youth,
        "children": children,
        "special_requests": special_requests,
        "status": "confirmed"
    }

    bookings.append(booking)

    flash(f"✅ Booking confirmed! Thank you {name.split()[0] if name else 'Guest'}!<br>"
          f"Table <strong>{table}</strong> for {total_guests} guests on {date_str} at {time} is now booked.<br>"
          f"You can cancel via the <a href='/admin/bookings'>admin page</a>.", "success")

    # Use 303 See Other to force GET on redirect (this often fixes stubborn 405 errors)
    return redirect(url_for("index"), code=303)


# Admin page
@app.route("/admin/bookings")
def admin_bookings():
    html = '<h1 style="text-align:center; color:#7fffd4; margin:40px;">Admin - Bookings</h1>'
    if not bookings:
        html += '<p style="text-align:center; color:#aaa;">No bookings yet.</p>'
    else:
        for b in bookings:
            html += f'''
            <div style="background:#1a2540; padding:20px; margin:15px auto; max-width:800px; border-radius:12px; border:1px solid #7fffd4;">
                <strong>{b["name"]}</strong> — {b["date"]} at {b["time"]}<br>
                Table: <strong>{b["table"]}</strong> | {b["adults"] + b["youth"] + b["children"]} guests<br>
                Status: <span style="color:lime;">{b["status"]}</span><br><br>
                <a href="/cancel/{b["id"]}" style="color:red; font-weight:bold;">Cancel this booking</a>
            </div>
            '''
    html += '<p style="text-align:center; margin-top:40px;"><a href="/" style="color:#7fffd4;">← Back to homepage</a></p>'
    return html


@app.route("/cancel/<int:booking_id>")
def cancel_booking(booking_id):
    for b in bookings:
        if b.get("id") == booking_id:
            b["status"] = "cancelled"
            flash(f"Booking #{booking_id} has been cancelled.", "success")
            break
    return redirect(url_for("admin_bookings"))


if __name__ == "__main__":
    print("🚀 NeoDiner running at http://127.0.0.1:5000")
    print("Admin: http://127.0.0.1:5000/admin/bookings")
    app.run(debug=True)