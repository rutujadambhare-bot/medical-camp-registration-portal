from flask import Flask, render_template, request, redirect, Response

app = Flask(__name__)
CAMPS = [('General Health Check-up Camp', '17 January 2027', 'Community Hall, Pimpri'), ('Eye Screening Camp', '7 February 2027', 'Municipal School, Akurdi'), ('Blood Donation Camp', '7 March 2027', 'College Auditorium, Pune')]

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
    return show(message=f"Thank you, {d['name']}. You are registered for the {d['camp']}.")

if __name__ == "__main__":
    app.run()
