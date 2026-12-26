import secrets
import sqlite3
from pathlib import Path

from flask import Flask, abort, render_template, request, session
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
DB = Path(__file__).with_name("users.db")


def connect():
    db = sqlite3.connect(DB)
    db.execute("CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT UNIQUE, password TEXT)")
    return db


@app.route("/")
@app.route("/signup", methods=["GET", "POST"])
def signup():
    error = None
    db = connect()
    try:
        # Only the first (admin) account can be created here
        if db.execute("SELECT 1 FROM users").fetchone():
            return "An admin account already exists."
        if request.method == "POST":
            form = request.form
            token = session.get("token")
            if not token or form.get("token") != token:
                abort(400)
            name = form.get("name", "").strip()
            email = form.get("email", "").strip().lower()
            password = form.get("password", "")
            if not name or not email:
                error = "Enter your name and email."
            elif len(password) < 12:
                error = "Use at least 12 characters for the password."
            elif password != form.get("confirm"):
                error = "Passwords do not match."
            else:
                with db:
                    db.execute("INSERT INTO users VALUES (?, ?, ?)",
                               (name, email, generate_password_hash(password)))
                return "Account created."
        session.setdefault("token", secrets.token_hex(16))
        return render_template("signup.html", error=error, token=session["token"])
    finally:
        db.close()
