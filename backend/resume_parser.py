from docx import Document
from pdfminer.high_level import extract_text

def parse_resume(file):

    filename=file.filename.lower()

    if filename.endswith(".pdf"):

        return extract_text(file)

    elif filename.endswith(".docx"):

        doc=Document(file)

        text=[]

        for para in doc.paragraphs:

            text.append(para.text)

        return " ".join(text)

    else:

        raise Exception("Unsupported file format")