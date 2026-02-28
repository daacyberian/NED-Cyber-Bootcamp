from flask import Flask, request, render_template, render_template_string, redirect, url_for, session
import re

app = Flask(__name__, 
            template_folder='../templates', 
            static_folder='../static')

app.secret_key = "badgepoint_event_2026_d0d713"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        session['registered'] = True
        session['name'] = request.form.get("name", "Student")
        return redirect(url_for('dashboard'))
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    if not session.get('registered'):
        return redirect(url_for('index'))
    return render_template("dashboard.html", name=session.get('name'))

@app.route("/generate", methods=["GET", "POST"])
def portal():
    if not session.get('registered'):
        return redirect(url_for('index'))

    if request.method == "POST":
        motto = request.form.get("motto", "")
        
        blacklist = ["config", "self", "class", "mro", "args", "form", "request", "builtins", "popen","flag",".txt"]
        if any(word in motto.lower() for word in blacklist):
            return render_template("portal.html", error="Security Block: Unauthorized keywords detected!")

        # Traversal logic only for non-SSTI inputs
        if not ("{{" in motto):
            if motto.count("../") > 2:
                motto = re.sub(r'(\.\.\/){3,}', '../../', motto)
            if motto.startswith("/"):
                motto = "../../" + motto.lstrip("/")

        # Direct template string execution to avoid HTML quote collision
        try:
            # HTML ko hum separate variable mein rakhenge
            html_start = """<html><head><link rel="stylesheet" href="/static/style.css"></head><body><div class="container"><h1>Official Badge Preview</h1><div class="welcome-msg" style="border: 3px double #D4AF37; padding: 25px; border-radius: 15px;"><h2 style="color: #D4AF37; letter-spacing: 2px;">TECH SYMPOSIUM 2026</h2><hr style="border: 0.5px solid #444; margin: 15px 0;"><p style="font-size: 1.4em; font-weight: bold; margin: 10px 0;">"""
            html_end = """</p><p style="color: #aaa; font-size: 0.9em;">Verified Participant • Tech Symposium 2026</p></div><br><a href="/generate"><button>Edit Quote</button></a></div></body></html>"""
            
            full_template = html_start + motto + html_end
            return render_template_string(full_template)
        except Exception as e:
            # Debugging ke liye aap print(e) use kar sakte hain
            return render_template("portal.html", error=f"Execution Error: {str(e)}")

    return render_template("portal.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
