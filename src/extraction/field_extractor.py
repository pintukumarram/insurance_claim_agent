# src/extraction/field_extractor.py

import re
from typing import Dict, Any


def extract_fields_from_text(text: str) -> Dict[str, Any]:
    """
    Extract key insurance claim fields from FNOL text.
    Uses regex + heuristics (LLM will be added later).
    """

    extracted = {}

    # -----------------------------
    # Policy Information
    # -----------------------------
    policy_number = re.search(r"POLICY NUMBER\s*[:\-]?\s*(\w+)", text, re.IGNORECASE)
    if policy_number:
        extracted["policyNumber"] = policy_number.group(1)

    # -----------------------------
    # Date of Loss
    # -----------------------------
    date_of_loss = re.search(
        r"DATE OF LOSS\s*(AND TIME)?\s*[:\-]?\s*([0-9/:\sAPMapm]+)",
        text,
        re.IGNORECASE,
    )
    if date_of_loss:
        extracted["incidentDateTime"] = date_of_loss.group(2).strip()

    # -----------------------------
    # Description of Accident
    # -----------------------------
    description = re.search(
        r"DESCRIPTION OF ACCIDENT\s*[:\-]?\s*(.+)",
        text,
        re.IGNORECASE,
    )
    if description:
        extracted["description"] = description.group(1).strip()

    # -----------------------------
    # Estimated Damage Amount
    # -----------------------------
    estimate = re.search(
        r"ESTIMATE AMOUNT\s*[:\-]?\s*\$?\s*([0-9,]+)",
        text,
        re.IGNORECASE,
    )
    if estimate:
        extracted["estimatedDamage"] = int(estimate.group(1).replace(",", ""))

    # -----------------------------
    # Vehicle / Asset Type
    # -----------------------------
    if "AUTOMOBILE" in text.upper():
        extracted["assetType"] = "Automobile"

    # -----------------------------
    # Claim Type (basic heuristic)
    # -----------------------------
    if re.search(r"INJURED|INJURY", text, re.IGNORECASE):
        extracted["claimType"] = "injury"
    else:
        extracted["claimType"] = "property"

    return extracted
