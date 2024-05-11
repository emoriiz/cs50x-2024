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

    # query the user from the database
    result_users = db.execute("SELECT * FROM users WHERE id = ?", session["user_id"])[0]

    # query the users portfolio from the database
    result_portfolio = db.execute("SELECT * FROM portfolio WHERE user_id = ?", session["user_id"])

    # list for saving the share information
    stocks_info = []

    # retrieve stock information for each stock in the portfolio and add it to the list
    for stock in result_portfolio:
        symbol = stock['symbol']
        stock_data = lookup(symbol)
        if stock_data:
            stock_info = {
                'symbol': symbol,
                'amount': stock['amount'],
                'latestPrice': stock_data['price'],
                'totalValue': stock['amount'] * stock_data['price']
            }
            stocks_info.append(stock_info)

    # calculation of the total value of the users current portfolio
    portfolio_value = sum(stock_info['totalValue'] for stock_info in stocks_info)

    return render_template("index.html", result_users=result_users, stocks_info=stocks_info, portfolio_value=portfolio_value)


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    if request.method == "GET":
        return render_template("buy.html")
    if request.method == "POST":
        # api request in the lookup funktion
        result = lookup(request.form.get("stock_buy"))
        if result == None:
            return apology("Stock not found")
        # if there is no input or the input is less than 1 return an error
        if not request.form.get("amount_buy") or int(request.form.get("amount_buy")) < 1:
            return apology("buy at least one share")
        # calculate the buying price
        buy_price = result["price"] * int(request.form.get("amount_buy"))

        # get the symbol in upper letters
        stock_symbol = result["symbol"]

        # request the users cash
        user_cash = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])
        user_cash = user_cash[0]['cash']

        # check if the user have enough money on there account
        if (buy_price) > user_cash:
            return apology("not enough money on your account")

        # calculate the users new cash
        user_new_cash = user_cash - buy_price

        # request the amount of stocks from this typ
        request_portfolio = db.execute(
            "SELECT amount FROM portfolio WHERE user_id = ? and symbol = ?", session["user_id"], stock_symbol)
        # if the user allready have some shares from this stock in his portfolio, just update the databases
        if request_portfolio:
            user_amount = request_portfolio[0]['amount']
            db.execute("UPDATE users SET cash = ? WHERE id = ?", user_new_cash, session["user_id"])
            user_new_amount = user_amount + int(request.form.get("amount_buy"))
            db.execute("UPDATE portfolio SET amount = ? WHERE user_id = ? and symbol = ?",
                       user_new_amount, session["user_id"], stock_symbol)
            # Insert trade in history table
            db.execute("INSERT INTO history (user_id , action, symbol, amount, current_price, total_price) VALUES (?, 'buy', ?, ?, ?, ?)",
                       session["user_id"], stock_symbol, int(request.form.get("amount_buy")), result["price"], buy_price)
            # Redirect user to home page
            return redirect("/")
        # if the user does not have this share in their portfolio, add a new line to the database
        else:
            db.execute("INSERT INTO portfolio (user_id, symbol, amount) VALUES (?, ?, ?)",
                       session["user_id"], stock_symbol, int(request.form.get("amount_buy")))
            db.execute("UPDATE users SET cash = ? WHERE id = ?", user_new_cash, session["user_id"])
            # Insert trade in history table
            db.execute("INSERT INTO history (user_id , action, symbol, amount, current_price, total_price) VALUES (?, 'buy', ?, ?, ?, ?)",
                       session["user_id"], stock_symbol, int(request.form.get("amount_buy")), result["price"], buy_price)
            return redirect("/")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    # query the users history from the database
    result_history = db.execute("SELECT * FROM history WHERE id = ?", session["user_id"])

    # list for saving the history information
    history_info = []

    # retrieve stock information for each stock in the portfolio and add it to the list
    for row in result_history:
        history_info = {
            'user_id': session["user_id"],
            'action': ,
            'symbol': ,
            'amount': .
            'current_price': ,
            'total_price': ,
            'time': 
        }

        symbol = stock['symbol']
        stock_data = lookup(symbol)
        if stock_data:
            stock_info = {
                'symbol': symbol,
                'amount': stock['amount'],
                'latestPrice': stock_data['price'],
                'totalValue': stock['amount'] * stock_data['price']
            }
            stocks_info.append(stock_info)

    # calculation of the total value of the users current portfolio
    portfolio_value = sum(stock_info['totalValue'] for stock_info in stocks_info)

    return render_template("history.html", history=history_info)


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
    # render template with search form
    if request.method == "GET":
        return render_template("quote.html")

    # give the result of the lookup funktion to the html template
    if request.method == "POST":
        result = lookup(request.form.get("quote"))
        return render_template("quoted.html", result=result)


# customized by me
@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    # if called with get method, then register page is loaded
    if request.method == "GET":
        return render_template("register.html")

    # if called with post method, then the registration is started
    if request.method == "POST":

        # is username entered
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # password is entered
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # is password entered a second time
        elif not request.form.get("check_password"):
            return apology("must provide password check", 403)

        # checked whether both passwords were entered in the same way
        elif request.form.get("password") != request.form.get("check_password"):
            return apology("password not equal", 403)

        # database query for the entered username
        db_username = db.execute(
            "SELECT username FROM users WHERE username = ?", request.form.get("username"))

        # run through all entries in db_user
        for user in db_username:
            username = user["username"]

            # if username is in db_username, then it is already registered and cannot be registered again
            if username == request.form.get("username"):
                return apology("username already taken", 403)

        # if not previously returned, the user is added to the database here with a hashed password
        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", request.form.get(
            "username"), generate_password_hash(request.form.get("password")))

        # after registration log the user in
        session["user_id"] = db.execute(
            "SELECT id FROM users WHERE username = ?", request.form.get("username"))

        # Redirect user to home page
        return redirect("/")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    if request.method == "GET":
        return render_template("sell.html")
    if request.method == "POST":
        # api request in the lookup funktion
        result = lookup(request.form.get("stock_sell"))
        if result == None:
            return apology("Stock not found")
        # if there is no input or the input is less than 1 return an error
        if not request.form.get("amount_sell") or int(request.form.get("amount_sell")) < 1:
            return apology("sell at least one share")
        # get the symbol in upper letters
        stock_symbol = result["symbol"]
        # request the amount of stocks from this typ
        request_portfolio = db.execute(
            "SELECT amount FROM portfolio WHERE user_id = ? and symbol = ?", session["user_id"], stock_symbol)
        # if the user allready have some shares from this stock in his portfolio, just update the databases
        if request_portfolio:
            # if the user have stocks of this typ
            user_amount = request_portfolio[0]['amount']
            # check if the user have enougt shares to sell
            if (user_amount < int(request.form.get("amount_sell"))):
                return apology("you dont have this amount of stocks of this typ")
            # calculate the sell price
            sell_price = result["price"] * int(request.form.get("amount_sell"))
            # request the users cash
            user_cash = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])
            user_cash = user_cash[0]['cash']
            # calculate the users new cash
            user_new_cash = user_cash + sell_price
            # update the users cash
            db.execute("UPDATE users SET cash = ? WHERE id = ?", user_new_cash, session["user_id"])
            # calculate the new amount of stocks
            user_new_amount = user_amount - int(request.form.get("amount_sell"))
            # update the amount of stock of the user
            db.execute("UPDATE portfolio SET amount = ? WHERE user_id = ? and symbol = ?",
                       user_new_amount, session["user_id"], stock_symbol)
            # if the user selled all stocks of a typ, delete the row in portfolio
            if user_new_amount == 0:
                db.execute("DELETE FROM portfolio WHERE user_id = ? and symbol = ?",
                           session["user_id"], stock_symbol)
            # Insert trade in history table
            db.execute("INSERT INTO history (user_id , action, symbol, amount, current_price, total_price) VALUES (?, 'sell', ?, ?, ?, ?)",
                       session["user_id"], stock_symbol, int(request.form.get("amount_sell")), result["price"], sell_price)
            # Redirect user to home page
            return redirect("/")
        # if the user does not have this share in their portfolio, add a new line to the database
        else:
            return apology("you dont have this stock")
