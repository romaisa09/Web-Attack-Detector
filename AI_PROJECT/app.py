from flask import Flask, render_template, request, redirect, session
import pickle
app = Flask(__name__)
app.secret_key = "ai_security_key"
model = pickle.load(open("attack_model.pkl","rb"))
vectorizer = pickle.load(open("vectorizer.pkl","rb"))
history = []
@app.route("/", methods=["GET","POST"])
def home():
    if "user" not in session:
        return redirect("/login")
    result = ""
    if request.method == "POST":
        data = request.form["data"]
        vect = vectorizer.transform([data])
        attack_type = model.predict(vect)[0]
        if attack_type == "Normal":
            result = "✔ Normal Request"
        else:
            result = f"🚨 Attack Type: {attack_type}"
        history.append(f"{data} ➜ {result}")
    return render_template("index.html", result=result, history=history)
@app.route("/login", methods=["GET","POST"])
def login():
    msg = ""
    if request.method == "POST":
        if request.form["user"] == "AIProject" and request.form["pass"] == "AI@1234":
            session.clear()
            session["user"] = "admin"
            return redirect("/")
        else:
            msg = "Invalid Login!"
    return render_template("login.html", msg=msg)
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")
if __name__ == "__main__":
    app.run(debug=True)