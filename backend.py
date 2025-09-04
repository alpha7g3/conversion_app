from reportlab.pdfgen import canvas
from PyPDF2  import PdfReader
from docx import Document
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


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

def pdf_to_txt(pdf_path, txt_path):
    reader = PdfReader(pdf_path)


    with open(txt_path, "w", encoding="utf-8") as f:

        for page in reader.pages:
            text = page.extract_text()
            if text:
                f.write(text)
                f.write("\n")

def docx_to_txt(docx_path, txt_path):
    document = Document(docx_path)

    with open(txt_path, "w", encoding="utf-8") as f:
       for  para in document.paragraphs:
            text = para.text.strip()
            if text:
                f.write(text)
                f.write("\n")

def docx_to_pdf(docx_path, pdf_path):
    document = Document(docx_path)

    pdf = SimpleDocTemplate(pdf_path)
    styles = getSampleStyleSheet()
    content = []


    for para in document.paragraphs:
        text = para.text.strip()
        if text:
            content.append(Paragraph(text, styles["Normal"]))
            content.append(Spacer(1, 12))

    pdf.build(content)

def txt_to_docx(txt_path,docx_path):
    doc = Document()

    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

        for line in lines:
            doc.add_paragraph(line.strip())

    doc.save(docx_path)

def pdf_to_docx(pdf_path,docx_path):

    reader = PdfReader(pdf_path)
    doc = Document()
    for page in reader.pages:
        text = page.extract_text()
        if text:
            doc.add_paragraph(text)
            doc.add_paragraph("")

    doc.save(docx_path)




