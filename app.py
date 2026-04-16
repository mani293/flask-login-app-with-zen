from flask import Flask, render_template, request, redirect
import pyodbc
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Connect to Zen DB using DSN
conn = pyodbc.connect("DSN=zen-db")

# Signup
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        hashed_password = generate_password_hash(password)
        email = request.form["email"]
        phonenumber = request.form["phonenumber"]
        origin = request.form["origin"]
    
        cur = conn.cursor()
        cur.execute(
    "INSERT INTO users (username, user_password, email, phonenumber, origin) VALUES (?, ?,?,?,?)",
    (username, hashed_password, email, phonenumber, origin)
)
        conn.commit()

        return redirect("/login")

    return render_template("signup.html")


# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"].strip()

        cur = conn.cursor()
        cur.execute(
    "SELECT * FROM users WHERE RTRIM(username)=?",
    (username,)
)
        user = cur.fetchone()
        if user:
             
            stored_password = user[1].strip().replace(" ","")
            print("Stored:", repr(stored_password))
            print("Entered:", repr(password))
            if check_password_hash(stored_password, password):
                return redirect("/dashboard")
        else:
            return "Invalid Credentials ❌"

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(debug=True)