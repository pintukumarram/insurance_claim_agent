# src/main.py

import sys
import json

from ingestion import extract_text_from_pdf, extract_text_from_txt
from extraction import extract_fields_from_text
from validation import validate_mandatory_fields
from routing import route_claim
from output import build_response
from utils.helpers import get_file_extension


def main(file_path: str):
    extension = get_file_extension(file_path)

    if extension == ".pdf":
        text = extract_text_from_pdf(file_path)
    elif extension == ".txt":
        text = extract_text_from_txt(file_path)
    else:
        raise ValueError("Unsupported file type")

    extracted_fields = extract_fields_from_text(text)
    missing_fields = validate_mandatory_fields(extracted_fields)
    route, reason = route_claim(extracted_fields, missing_fields)

    final_response = build_response(
        extracted_fields=extracted_fields,
        missing_fields=missing_fields,
        route=route,
        reasoning=reason
    )

    print("\n===== FINAL JSON OUTPUT =====\n")
    print(json.dumps(final_response, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python src/main.py <path_to_fnol_file>")
        sys.exit(1)

    main(sys.argv[1])
