from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime, date

app = Flask(__name__)
app.secret_key = "neodiner123"

bookings = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        print("POST mottagen!")   # Detta ska synas i terminalen

        name = request.form.get("name", "").strip()

        if not name:
            flash("Du måste skriva ditt namn!", "error")
            return redirect(url_for("booking"), code=303)

        flash(f"✅ Bokning bekräftad! Tack {name}!", "success")
        return redirect(url_for("index"), code=303)

    return render_template("booking.html")

if __name__ == "__main__":
    print("🚀 Servern körs på http://127.0.0.1:5000")
    app.run(debug=True)