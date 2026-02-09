# src/output/response_builder.py

from typing import Dict, List


def build_response(
    extracted_fields: Dict,
    missing_fields: List[str],
    route: str,
    reasoning: str
) -> Dict:
    """
    Builds the final JSON response as required by the assignment.
    """

    response = {
        "extractedFields": extracted_fields,
        "missingFields": missing_fields,
        "recommendedRoute": route,
        "reasoning": reasoning
    }

    return response
