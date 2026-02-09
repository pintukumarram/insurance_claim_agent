# src/config/constants.py

# Mandatory fields required for processing a claim
MANDATORY_FIELDS = [
    "policyNumber",
    "incidentDateTime",
    "description",
    "claimType",
    "estimatedDamage"
]

# Fraud-related keywords (used later)
FRAUD_KEYWORDS = [
    "fraud",
    "staged",
    "inconsistent"
]

# Routing threshold
FAST_TRACK_LIMIT = 25000
