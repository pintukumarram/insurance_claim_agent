# src/app.py

from flask import Flask, request, jsonify, render_template
import os
import tempfile

from ingestion import extract_text_from_pdf, extract_text_from_txt
from extraction import extract_fields_from_text
from validation import validate_mandatory_fields
from routing import route_claim
from output import build_response
from utils.helpers import get_file_extension

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health_check():
    return {"status": "ok"}

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/process-claim", methods=["POST"])
def process_claim():
    """
    Upload FNOL PDF or TXT and get claim routing decision.
    """

    # ✅ Correct file check
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded. Use form-data with key 'file'."}), 400

    uploaded_file = request.files["file"]

    if uploaded_file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    # ✅ Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        uploaded_file.save(tmp.name)
        file_path = tmp.name

    try:
        extension = get_file_extension(uploaded_file.filename)

        if extension == ".pdf":
            text = extract_text_from_pdf(file_path)
        elif extension == ".txt":
            text = extract_text_from_txt(file_path)
        else:
            return jsonify({"error": "Unsupported file type"}), 400

        extracted_fields = extract_fields_from_text(text)
        missing_fields = validate_mandatory_fields(extracted_fields)
        route, reason = route_claim(extracted_fields, missing_fields)

        response = build_response(
            extracted_fields,
            missing_fields,
            route,
            reason
        )

        return jsonify(response)

    finally:
        os.remove(file_path)


if __name__ == "__main__":
    app.run(debug=True)
