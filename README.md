# 🚗 Autonomous Insurance Claims Processing Agent

An end-to-end AI-assisted system that processes FNOL (First Notice of Loss) insurance documents, extracts key information, validates mandatory fields, and automatically routes claims to the appropriate workflow with explainable reasoning.

This project simulates a **real-world insurance automation use case**, similar to systems used by insurers for claims triage and processing.

---

## 📌 Problem Statement

Insurance companies receive thousands of FNOL documents daily in PDF or text format.  
Manual processing is slow, error-prone, and costly.

This project builds a **lightweight autonomous agent** that:
- Extracts key claim fields from FNOL documents
- Detects missing or incomplete information
- Applies business rules to route claims
- Explains the routing decision clearly
- Outputs results in structured JSON format

---

## 🧠 Key Features

- 📄 FNOL PDF / TXT ingestion  
- 🔍 Rule-based field extraction  
- ✅ Mandatory field validation  
- 🚦 Intelligent claim routing  
- 🧾 Explainable decision logic  
- 🔗 JSON-based output (API-ready)

---

## 🏗️ Architecture Overview

## Project folder structure

insurance-claims-agent/
├── data/
│ └── raw/
│ └── fnol_sample_1.pdf
│
├── src/
│ ├── ingestion/
│ ├── extraction/
│ ├── validation/
│ ├── routing/
│ ├── output/
│ ├── config/
│ ├── utils/
│ └── main.py
│
├── requirements.txt
├── README.md
└── run.sh


---

## 📊 Business Rules Implemented

| Condition | Route |
|---------|------|
| Missing mandatory fields | Manual Review |
| Fraud keywords detected | Investigation Flag |
| Injury-related claim | Specialist Queue |
| Damage < 25,000 | Fast-track |
| Otherwise | Standard Processing |

---

## ▶️ How to Run (CLI Mode)

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt


2️⃣ Run the pipeline
python src/main.py data/raw/fnol_sample_1.pdf

🧾 Sample Output
{
  "extractedFields": {
    "policyNumber": "ABC123",
    "claimType": "property"
  },
  "missingFields": ["estimatedDamage"],
  "recommendedRoute": "Manual Review",
  "reasoning": "Mandatory fields missing: estimatedDamage."
}


🚀 Future Enhancements

LLM-based extraction for higher accuracy

Flask REST API (implemented)

OCR support for scanned PDFs

Database integration

Fraud scoring using ML models


👨‍💻 Author

Pintu Kumar Ram
Aspiring AI / ML Engineer

