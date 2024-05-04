import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""
    return apology("TODO")


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    return apology("TODO")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    return apology("TODO")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""
    return apology("TODO")


# customized by me
@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    # if called with get method, then register page is loaded
    if request.method == "GET":
        return render_template("register.html")

    # wenn mit post Methode aufgerufen, dann wird die registrierung gestartet
    if request.method == "POST":

        # ist username eingegeben
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # ist passwort eingegeben
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # ist passwort ein zweites mal eingegeben
        elif not request.form.get("check_password"):
            return apology("must provide password check", 403)

        # geprüft ob passwort beide passwörter gleich eingeben wurden
        elif request.form.get("password") != request.form.get("check_password"):
            return apology("password not equal", 403)

        # Datenbankabfrage nach dem eingegebenen username
        db_username = db.execute("SELECT username FROM users WHERE username = ?", request.form.get("username"))

        # durchlaufe alle Einträge in db_usernames
        for row in db_username:
            checked_username = row['username']

            # wenn username in db_username, dann ist er bereits registriert und kann nicht erneut registriert werden
            if checked_username == request.form.get("username"):
                return apology("username already taken", 403)

        # wenn vorher nicht returned wurde, wird hier der Benutzer mit einem gehashten Passwort in der Datenbank hinzugefügt
        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", request.form.get("username"), generate_password_hash(request.form.get("password")))

        # redirect to login page
        return redirect("/login")




    # generate_password_hash


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    return apology("TODO")
