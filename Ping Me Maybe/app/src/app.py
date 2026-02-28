from flask import Flask, request, render_template
import subprocess
import os

app = Flask(__name__, 
            template_folder='../templates', 
            static_folder='../static')

def sanitize_and_check(user_input):
    temp = user_input
    while "....//" in temp:
        temp = temp.replace("....//", "../")
    
    if temp.count("../") > 2:
        return None, "Forbidden: Too many directory levels!"
    
    clean = user_input.replace("../", "")
    return clean, None

@app.route("/", methods=["GET", "POST"])
def index():
    output = ""
    error = ""
    if request.method == "POST":
        user_input = request.form.get("host", "").strip()
        
        clean_input, err = sanitize_and_check(user_input)
        
        if err:
            error = err
        elif any(x in clean_input.lower() for x in ["cat", "flag", ";", "&&", "||", "head", "cd"]):
            error = "Forbidden: Input contains blocked characters or keywords!"
        else:
            cmd = f"ping -c 3 {clean_input}"
            try:
                process = subprocess.run(
                    cmd, shell=True, capture_output=True, text=True, timeout=5
                )
                if process.returncode != 0:
                    output = process.stdout + process.stderr
                    error = "Execution Error!"
                else:
                    output = process.stdout
            except subprocess.TimeoutExpired:
                error = "Request timed out."
            except Exception:
                error = "Host unreachable."
                
    return render_template("index.html", output=output, error=error)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
