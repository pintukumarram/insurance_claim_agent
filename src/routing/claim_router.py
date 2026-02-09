# src/routing/claim_router.py

from typing import Dict, List, Tuple
from config.constants import FRAUD_KEYWORDS, FAST_TRACK_LIMIT


def route_claim(
    extracted_fields: Dict,
    missing_fields: List[str]
) -> Tuple[str, str]:
    """
    Determines the routing decision and reasoning for a claim.
    """

    description = extracted_fields.get("description", "").lower()
    claim_type = extracted_fields.get("claimType")
    estimated_damage = extracted_fields.get("estimatedDamage")

    # 1️⃣ Fraud check (highest priority)
    for keyword in FRAUD_KEYWORDS:
        if keyword in description:
            return (
                "Investigation Flag",
                f"Claim description contains fraud-related keyword: '{keyword}'."
            )

    # 2️⃣ Missing mandatory fields
    if missing_fields:
        return (
            "Manual Review",
            f"Mandatory fields missing: {', '.join(missing_fields)}."
        )

    # 3️⃣ Injury claims
    if claim_type == "injury":
        return (
            "Specialist Queue",
            "Claim involves injury and requires specialist handling."
        )

    # 4️⃣ Fast-track eligibility
    if estimated_damage is not None and estimated_damage < FAST_TRACK_LIMIT:
        return (
            "Fast-track",
            f"Estimated damage ({estimated_damage}) is below fast-track limit."
        )

    # 5️⃣ Default route
    return (
        "Standard Processing",
        "Claim does not meet any special routing conditions."
    )
