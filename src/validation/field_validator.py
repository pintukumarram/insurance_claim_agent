# src/validation/field_validator.py

from typing import Dict, List
from config.constants import MANDATORY_FIELDS


def validate_mandatory_fields(extracted_fields: Dict) -> List[str]:
    """
    Checks which mandatory fields are missing or empty.
    Returns a list of missing field names.
    """
    missing_fields = []

    for field in MANDATORY_FIELDS:
        value = extracted_fields.get(field)

        if value is None or value == "":
            missing_fields.append(field)

    return missing_fields
