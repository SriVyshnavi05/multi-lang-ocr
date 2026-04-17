import os
import base64
import re
from flask import Flask, request, render_template, redirect, url_for
from google.cloud import vision
from langdetect import detect

# 🔹 Set credentials
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\venka\Desktop\major project\ocr-project.json"

app = Flask(__name__)
client = vision.ImageAnnotatorClient()

ocr_result = {}

# 🔹 Document Intelligence
def extract_document_intelligence(text):
    data = {}

    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}", text)
    phones = re.findall(r"\b\d{10}\b", text)
    dates = re.findall(r"\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b", text)
    amounts = re.findall(r"[₹$]\s?\d+(?:,\d{3})*(?:\.\d{2})?", text)

    if emails: data["Emails"] = emails
    if phones: data["Phone Numbers"] = phones
    if dates: data["Dates"] = dates
    if amounts: data["Amounts"] = amounts

    return data

# 🔹 Table Detection (basic)
def extract_tables(response):
    tables = []

    for page in response.full_text_annotation.pages:
        for block in page.blocks:
            if block.block_type == 3:  # TABLE block
                table = []
                for paragraph in block.paragraphs:
                    row = []
                    for word in paragraph.words:
                        word_text = ''.join([symbol.text for symbol in word.symbols])
                        row.append(word_text)
                    if row:
                        table.append(row)
                if table:
                    tables.append(table)

    return tables

@app.route("/", methods=["GET", "POST"])
def index():
    global ocr_result

    if request.method == "POST":
        file = request.files.get("image")

        if file and file.filename != "":
            content = file.read()
            image_data = base64.b64encode(content).decode("utf-8")

            image = vision.Image(content=content)
            response = client.document_text_detection(image=image)

            extracted_text = response.full_text_annotation.text

            word_confidences = []
            boxes = []

            for page in response.full_text_annotation.pages:
                for block in page.blocks:
                    for paragraph in block.paragraphs:
                        for word in paragraph.words:
                            word_confidences.append(word.confidence)
                            v = word.bounding_box.vertices
                            boxes.append([v[0].x, v[0].y, v[2].x, v[2].y])

            avg_confidence = (sum(word_confidences)/len(word_confidences)*100) if word_confidences else None

            try:
                language = detect(extracted_text) if extracted_text.strip() else ""
            except:
                language = "Unknown"
            doc_intel = extract_document_intelligence(extracted_text)
            tables = extract_tables(response)

            ocr_result = {
                "text": extracted_text,
                "language": language,
                "confidence": avg_confidence,
                "image": image_data,
                "boxes": boxes,
                "doc_intel": doc_intel,
                "tables": tables
            }

        return redirect(url_for("index"))

    data = ocr_result.copy()
    ocr_result.clear()

    return render_template("index.html",
        extracted_text=data.get("text", ""),
        language=data.get("language", ""),
        avg_confidence=data.get("confidence"),
        image_data=data.get("image", ""),
        boxes=data.get("boxes", []),
        doc_intel=data.get("doc_intel", {}),
        tables=data.get("tables", [])
    )

if __name__ == "__main__":
    app.run(debug=True)