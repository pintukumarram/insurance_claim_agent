# src/extraction/llm_prompts.py

EXTRACTION_PROMPT_TEMPLATE = """
You are an insurance claims assistant.

Extract the following fields from the FNOL document text and return valid JSON:
- Policy Number
- Incident Date and Time
- Location
- Description
- Claim Type
- Estimated Damage
- Asset Type

FNOL TEXT:
{fnol_text}
"""
