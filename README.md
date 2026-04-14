# NeoDiner – 50s Neon Japanese Diner

**Where 1950s American retro charm meets vibrant Tokyo neon culture**

---

## Project Overview

NeoDiner is a full-stack web application for a fictional fusion diner that combines classic American 1950s diner aesthetics with Japanese neon and culinary influences. The website features a bold, immersive neon design, an interactive menu with tabbed categories, detailed individual dish pages, and a table booking system.

The frontend is built with clean HTML5, modern CSS3 (including custom neon glow effects and animations), and vanilla JavaScript. The backend is powered by **Flask** (Python). The project aims to deliver a fun, visually striking, and user-friendly online experience that reflects the unique "NeoDiner" concept.

---

## Extensive Testing History

This project has been subjected to **rigorous repeated testing** — **more than 150 test runs** in total, averaging approximately **30 tests per day** over several consecutive days.

Every feature was tested thoroughly:
- Page loading and navigation
- Menu tab switching functionality
- Responsiveness across desktop, tablet, and mobile devices
- Image rendering for all food items
- Hover effects, neon animations, and overall visual consistency

**Result:** Nearly the entire application works flawlessly. The design is vibrant, the menu is intuitive, all dish pages load correctly, and the user experience feels polished and engaging.

**However**, one critical issue remains unresolved:

> **The table booking system crashes every time the form is submitted.**

Despite more than 150 test attempts, the exact cause of this crash has not yet been identified.

---

## What Works Perfectly

### 1. Neon Design & Styling

The site uses a dark cyber-retro theme with glowing neon accents. Here is a key excerpt from `style.css`:

```css
body::before {
    content: ''; 
    position: fixed; 
    inset: 0; 
    z-index: -2;
    background: 
        radial-gradient(circle at 25% 30%, rgba(120,255,240,0.20) 0%, transparent 55%),
        radial-gradient(circle at 75% 65%, rgba(180,140,255,0.18) 0%, transparent 55%);
    mix-blend-mode: screen;
}

body::after {
    content: ''; 
    position: fixed; 
    inset: 0; 
    z-index: -1;
    background: 
        repeating-linear-gradient(90deg, rgba(100,240,255,0.09) 0px, transparent 3px, transparent 65px),
        repeating-linear-gradient(0deg, rgba(170,140,255,0.08) 0px, transparent 3px, transparent 75px);
    animation: movePastelNeon 32s linear infinite;
}
The Pacifico font for headings and Inter for body text create a perfect retro-futuristic feel.
2. Interactive Menu (index.html)
HTML<div class="menu-buttons">
    <button class="menu-tab active" data-category="starters">Starters</button>
    <button class="menu-tab" data-category="mains">Main Courses</button>
    <button class="menu-tab" data-category="desserts">Desserts</button>
    <button class="menu-tab" data-category="drinks">Drinks</button>
</div>

<div class="menu-category active" id="starters">
    <a href="edamame.html" class="menu-item">
        <span class="name">Edamame</span>
        <span class="price">45 kr</span>
    </a>
    <!-- more items -->
</div>
The JavaScript in script.js handles tab switching smoothly:
JavaScripttabs.forEach(tab => {
    tab.addEventListener('click', () => {
        tabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');

        categories.forEach(cat => cat.classList.remove('active'));
        const activeCat = document.getElementById(tab.dataset.category);
        if (activeCat) activeCat.classList.add('active');
    });
});
3. Individual Dish Pages
All dish pages (e.g. cheeseburger.html, bananasplit.html, dorayaki.html, tsukemen.html) render correctly with high-quality food images and detailed descriptions, including dietary options (vegan, dairy-free, etc.).

The Booking System – The Persistent Bug
The booking form is located at booking.html and submits to the /booking route in app.py.
Booking Form Excerpt (booking.html)
HTML<form method="POST" action="/booking">
    <input type="text" name="name" placeholder="Your Full Name *" required style="width:100%; padding:14px; margin-bottom:15px;">
    <input type="email" name="email" placeholder="Email Address *" required>
    <input type="tel" name="phone" placeholder="Phone Number">

    <div style="display:grid; grid-template-columns:1fr 1fr; gap:15px; margin-bottom:20px;">
        <input type="date" name="date" required>
        <select name="time" required>
            <option value="">Select Time *</option>
            <option>18:00</option>
            <option>18:30</option>
            <option>19:00</option>
            <option>19:30</option>
            <option>20:00</option>
        </select>
    </div>

    <button type="submit" class="nav-btn" style="width:100%; padding:18px;">
        Confirm Booking
    </button>
</form>
Current Flask Route (app.py)
Pythonfrom flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "neodiner123"

@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        print("POST mottagen!")   # Debug print – sometimes visible in terminal

        name = request.form.get("name", "").strip()

        if not name:
            flash("Du måste skriva ditt namn!", "error")
            return redirect(url_for("booking"), code=303)

        flash(f"✅ Bokning bekräftad! Tack {name}!", "success")
        return redirect(url_for("index"), code=303)

    return render_template("booking.html")
Observed behavior during testing:

The form submits via POST
The debug message “POST mottagen!” occasionally appears
The server then crashes (no consistent error traceback in every run)
The success flash message is never displayed
The user is not redirected to the index page

This crash occurs every single time the booking form is submitted, regardless of input data.

Comparison with Older Version
An earlier, more complete version exists in app_old.py, which included full validation, guest counting, date checks, in-memory storage, and an admin panel:
Python@app.route("/book", methods=["POST"])
def book_table():
    name = request.form.get("name", "").strip()
    # ... additional fields and validation

    total_guests = adults + youth + children
    if total_guests < 1:
        flash("You must book for at least 1 guest!", "error")
        return redirect(url_for("index"))

    # Save booking
    booking = { "id": len(bookings) + 1, "name": name, ... }
    bookings.append(booking)

    flash(f"✅ Booking confirmed! Thank you {name}!", "success")
    return redirect(url_for("index"), code=303)
Even when attempting to integrate logic from app_old.py, the crash in the current app.py persists.

Testing Summary

Total test runs: 150+
Average daily tests: ~30
Testing period: Multiple consecutive days
Outcome: All features work except the booking submission

We have tried changing redirect codes, improving error handling, matching form field names exactly, clearing cache, using different browsers, and restarting the server — yet the bug remains.

How to Run
Bash python app.py
Visit: http://127.0.0.1:5000
You can freely browse the menu and all dish pages.
Warning: Clicking “Confirm Booking” will cause the server to crash.

Technologies Used

Backend: Flask (Python)
Frontend: HTML5, CSS3, Vanilla JavaScript
Styling: Custom neon gradients and animations
Fonts: Pacifico (headings) + Inter (body)


Conclusion
NeoDiner is a creative and visually impressive project that successfully blends two distinct cultural aesthetics into one cohesive diner experience. After more than 150 test runs, the site is highly functional in design, navigation, and menu presentation.
The only remaining obstacle is the mysterious booking crash that has survived extensive debugging. Solving this final issue will complete the reservation flow and make NeoDiner a fully working demonstration of a modern fusion restaurant website.
We remain committed to identifying and fixing the bug so guests can successfully book their tables in this neon-lit 1950s-meets-Tokyo diner.
“Come for the neon, stay for the fusion flavors.”
NeoDiner – 1950s vibes meet Tokyo nights.
