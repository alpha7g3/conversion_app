from flask import Flask, render_template, request, send_file
import os
from backend import docx_to_pdf,txt_to_pdf
from backend import docx_to_txt,pdf_to_txt
from backend import txt_to_docx,pdf_to_docx

app = Flask(__name__)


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

    if target_format == "pdf":
        input_path = os.path.join("uploads", file.filename)
        output_path = os.path.join("uploads", "Brokit.pdf")

        if file.filename.endswith(".txt"):
          txt_to_pdf(input_path, output_path)

        elif file.filename.endswith(".docx"):
            docx_to_pdf(input_path, output_path)

        else:
            return "Unsupported file format for PDF conversion!"

        return send_file(output_path, as_attachment=True)

    elif target_format == "TXT":
        input_path = os.path.join("uploads", file.filename)
        output_path = os.path.join("uploads", "Brokit.txt")

        if file.filename.endswith(".pdf"):
            pdf_to_txt(input_path, output_path)

        elif file.filename.endswith(".docx"):
            docx_to_txt(input_path, output_path)

        else:
            return "Unsupported file format for TXT conversion!"

        return send_file(output_path, as_attachment=True)

    elif target_format == "DOCX":
        input_path = os.path.join("uploads", file.filename)
        output_path = os.path.join("uploads", "Brokit.docx")

        if file.filename.endswith(".txt"):
           txt_to_docx (input_path, output_path)

        elif file.filename.endswith(".pdf"):
            pdf_to_docx (input_path, output_path)


        else:
            return "Unsupported file format for Docx conversion!"

        return send_file(output_path, as_attachment=True)

    else:
        return "Conversion not implemented yet!"


if __name__ == "__main__":
    app.run(debug=True)