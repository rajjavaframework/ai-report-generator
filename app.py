from flask import Flask, render_template, request, send_file, redirect, url_for
from generator import generate_report
from formatter import create_doc
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        topic = request.form["topic"]
        report_type = request.form["type"]

        content = generate_report(topic, report_type)
        file_path = create_doc(topic, content)

        return redirect(url_for("success", file=file_path))

    return render_template("index.html")


@app.route("/success")
def success():
    file = request.args.get("file")
    return render_template("success.html", file=file)


@app.route("/download")
def download():
    file = request.args.get("file")
    return send_file(file, as_attachment=True)


# ✅ DEPLOYMENT BLOCK (VERY IMPORTANT)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)