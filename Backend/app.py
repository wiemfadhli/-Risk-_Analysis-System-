from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
import pdfplumber
from LLM import analyze_with_llm
# --------------------------
# Flask App
# --------------------------
app = Flask(__name__)
CORS(app)

# --------------------------
# Upload Folder
# --------------------------
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# --------------------------
# Extract PDF Text Function
# --------------------------
def extract_pdf_text(file_path):
    text = ""

    try:
        with pdfplumber.open(file_path) as pdf:

            for page_number, page in enumerate(pdf.pages):

                page_text = page.extract_text()

                if page_text:
                    text += f"\n--- Page {page_number + 1} ---\n"
                    text += page_text

        return text.strip()

    except Exception as e:
        return f"Error while extracting PDF: {str(e)}"


# --------------------------
# API Route
# --------------------------
@app.route("/extract", methods=["POST"])
def extract():

    # Check if file exists
    if "file" not in request.files:
        return jsonify({
            "success": False,
            "error": "No file uploaded"
        }), 400

    file = request.files["file"]

    # Check empty filename
    if file.filename == "":
        return jsonify({
            "success": False,
            "error": "Empty filename"
        }), 400

    # Allow only PDF
    if not file.filename.lower().endswith(".pdf"):
        return jsonify({
            "success": False,
            "error": "Only PDF files are allowed"
        }), 400

    try:
        # Secure filename
        filename = secure_filename(file.filename)

        # Save file
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)

        # Extract text
        text = extract_pdf_text(filepath)
        risk=analyze_with_llm(text)

        return jsonify({
            "success": True,
            "filename": filename,
            "text":  risk,
            "length": len( risk)
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# --------------------------
# Home Route
# --------------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "PDF Text Extraction API Running"
    })


# --------------------------
# Run App
# --------------------------
if __name__ == "__main__":
    app.run(debug=True)