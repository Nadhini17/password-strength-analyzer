from flask import Flask, render_template, request
import re, random, string, secrets

app = Flask(__name__)

def check_password(pwd):
    score = 0
    feedback = []

    if len(pwd) >= 8:
        score += 1
    else:
        feedback.append("At least 8 characters irukanum")

    if re.search(r"[A-Z]", pwd):
        score += 1
    else:
        feedback.append("Oru Capital Letter (A-Z) add pannu")

    if re.search(r"[a-z]", pwd):
        score += 1
    else:
        feedback.append("Oru Small Letter (a-z) add pannu")

    if re.search(r"\d", pwd):
        score += 1
    else:
        feedback.append("Oru Number (0-9) add pannu")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", pwd):
        score += 1
    else:
        feedback.append("Oru Symbol (!@#$) add pannu")

    if score <= 2:
        strength = "Weak"
        color = "red"
    elif score <= 4:
        strength = "Medium"
        color = "orange"
    else:
        strength = "Strong"
        color = "green"

    return strength, color, score, feedback

def suggest_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(chars) for _ in range(12))

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        pwd = request.form.get("password", "")
        strength, color, score, feedback = check_password(pwd)
        result = {
            "password": pwd,
            "strength": strength,
            "color": color,
            "score": score,
            "feedback": feedback,
            "suggestion": suggest_password() if strength != "Strong" else None
        }
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)