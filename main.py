from flask import Flask, render_template, request, send_file
import os
from reportlab.pdfgen import canvas

app = Flask(__name__)


def txt_to_pdf(txt_path, pdf_path):
    c = canvas.Canvas(pdf_path)
    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    y = 800
    for line in lines:
        c.drawString(50, y, line.strip())
        y -= 20
        if y < 50:
            c.showPage()
            y = 800
    c.save()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/convert", methods=["POST"])
def convert():
    file = request.files["uploaded_file"]
    target_format = request.form["format"]


    input_path = os.path.join("uploads", file.filename)
    os.makedirs("uploads", exist_ok=True)
    file.save(input_path)

    if target_format == "pdf" and file.filename.endswith(".txt"):
        output_path = os.path.join("uploads", "converted.pdf")
        txt_to_pdf(input_path, output_path)
        return send_file(output_path, as_attachment=True)
    else:
        return "Conversion not implemented yet!"

if __name__ == "__main__":
    app.run(debug=True)