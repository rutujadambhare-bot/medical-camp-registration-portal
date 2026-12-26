from flask import Flask, render_template, request, redirect, Response
import os, sqlite3

app = Flask(__name__)
CAMPS = [('General Health Check-up Camp', '17 January 2027', 'Community Hall, Pimpri'), ('Eye Screening Camp', '7 February 2027', 'Municipal School, Akurdi'), ('Blood Donation Camp', '7 March 2027', 'College Auditorium, Pune')]
DB = os.environ.get("DB_PATH", "camp.db")

def query(sql, args=()):
    con = sqlite3.connect(DB)
    with con:
        rows = con.execute(sql, args).fetchall()
    con.close()
    return rows

query("""CREATE TABLE IF NOT EXISTS participants(
    id INTEGER PRIMARY KEY, name TEXT, age INTEGER, phone TEXT, camp TEXT,
    UNIQUE(phone, camp))""")

def validate(d):
    errors = []
    if not d["name"]:
        errors.append("Enter your name.")
    if not (d["age"].isdecimal() and 1 <= int(d["age"]) <= 120):
        errors.append("Enter an age from 1 to 120.")
    if not (len(d["phone"]) == 10 and d["phone"].isdecimal()):
        errors.append("Enter a 10-digit contact number.")
    if d["camp"] not in [c[0] for c in CAMPS]:
        errors.append("Select a camp.")
    return errors

def show(data=None, errors=None, message=None):
    return render_template("index.html", camps=CAMPS, data=data or {}, errors=errors, message=message)

@app.route("/")
def home():
    return show()

@app.route("/register", methods=["POST"])
def register():
    d = {k: request.form.get(k, "").strip() for k in ("name", "age", "phone", "camp")}
    errors = validate(d)
    if errors:
        return show(d, errors), 400
    try:
        query("INSERT INTO participants(name, age, phone, camp) VALUES (?,?,?,?)",
              (d["name"], int(d["age"]), d["phone"], d["camp"]))
    except sqlite3.IntegrityError:
        return show(d, ["This number is already registered for this camp."]), 409
    return show(message=f"Thank you, {d['name']}. You are registered for the {d['camp']}.")

def is_admin():
    a = request.authorization
    return bool(a) and a.username == "admin" and a.password == os.environ.get("ADMIN_PASSWORD", "admin123")

def login():
    return Response("Login required", 401, {"WWW-Authenticate": 'Basic realm="Admin"'})

@app.route("/admin")
def admin():
    if not is_admin():
        return login()
    return render_template("admin.html", rows=query("SELECT * FROM participants ORDER BY id DESC"))

@app.route("/admin/delete/<int:pid>", methods=["POST"])
def delete(pid):
    if not is_admin():
        return login()
    query("DELETE FROM participants WHERE id = ?", (pid,))
    return redirect("/admin")

if __name__ == "__main__":
    app.run()
