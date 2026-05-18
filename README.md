# 🚀 ASAP: AdiShila Smart Automation Pipeline
**Enterprise-Grade B2B Sales Automation & AI Enablement Engine for Go-Brics**

ASAP (AdiShila Smart Automation Pipeline) is a highly scalable, fault-tolerant, and artificially intelligent lead ingestion and processing engine. Designed specifically for the Task T12 Go-Brics Shopping Market automation requirement, it bridges custom Python microservices with low-code n8n cloud orchestration.

---

## 🌟 Core Features

### 1. ⚡ Asynchronous Ingestion & Processing
* **FastAPI Gateway:** Accepts incoming webhook payloads instantly (returning `202 Accepted`) to prevent bottlenecks during high-volume traffic.
* **Celery & Redis:** Offloads payload processing, schema validation, and database operations to background workers.
* **Exponential Backoff:** If the downstream n8n webhook fails or times out, Celery automatically queues and retries the task with escalating time delays.

### 2. 🧠 AI-Powered Intelligence & Generative Drafting
* **Intent Extraction:** Scans raw unstructured inquiry notes and scores the buyer's intent (`HOT`, `WARM`, `COLD`).
* **Persona Identification:** Dynamically maps buyers into categories like *Vastu Consultant*, *Wholesale Buyer*, or *Corporate Gifting*.
* **Generative AI Outreach:** Automatically drafts a hyper-personalized, context-aware email or WhatsApp reply tailored to the customer's specific needs and SKU selection.

### 3. 🛡️ Aerospace-Grade Cryptography
* **Zero Tampering Guarantee:** Before ANY data leaves the Python backend for n8n or third-party CRM tools, the payload is signed using **HMAC-SHA256** with an ultra-secure shared hardware-level key.
* **Man-In-The-Middle Prevention:** Webhooks are mathematically verifiable. If a single byte is intercepted or altered along the flight path, the signature invalidates and n8n drops the payload automatically.

### 4. 🗄️ Dead Letter Queue (DLQ) & Zero Data Loss
* **Pydantic V2 Strict Validation:** Ensures incoming data matches strict schemas (e.g., E.164 phone number formatting, Valid SKUs).
* **DLQ Routing:** Invalid payloads DO NOT crash the API. Instead, they are gracefully routed to a secure SQLite `DeadLetterQueue` table for human operational review. 

---

## 📂 Repository Structure
```text
📦 task_t12_automation
 ┣ 📂 docs_and_blueprints/       # Architectural diagrams, logic flow, and n8n webhook imports
 ┃ ┣ 📜 WORKFLOW_DIAGRAM.md      # Mermaid representation of the Celery/DLQ/AI flow
 ┃ ┗ 📜 n8n_workflow_export.json # The importable n8n nodes featuring the HMAC Crypto Verifier
 ┣ 📂 exports_and_proofs/        # Generated visual reporting and execution proofs
 ┃ ┣ 📜 TASK_T12_Proof.pdf       # 72-Hour execution terminal logs and architecture proof
 ┃ ┗ 📜 ASAP_Detailed_Summary.pdf# Multi-color Go-Brics aesthetic executive summary
 ┣ 📜 main.py                    # FastAPI Webhook Ingestion Entry Point
 ┣ 📜 tasks.py                   # Celery asynchronous task logic and retry handlers
 ┣ 📜 models.py                  # SQLAlchemy Database schema (LeadCRM, DLQ)
 ┣ 📜 security_layer.py          # HMAC-SHA256 and Cryptography implementation
 ┣ 📜 llm_scorer.py              # AI Intent Scoring and Generative Outreach Engine
 ┣ 📜 test_runner.py             # 72-Hour Simulation testing script
 ┗ 📜 requirements.txt           # Python dependencies
```

---

## 🚀 Setup & Execution

**1. Install Dependencies**
```bash
pip install -r requirements.txt
pip install cryptography fpdf  # Explicitly required for Aerospace Security & PDF logic
```

**2. Initialize Database**
Run the models script to auto-generate the SQLite tables:
```bash
python models.py
```

**3. Run the Simulation Proofs**
To run the exact 72-hour test simulation and auto-generate the aesthetic PDFs:
```bash
# Ensure UTF-8 is exported for Emojis
python test_runner.py
python generate_pdf.py
python generate_detailed_summary.py
```

---

*Built for Go-Brics Business Lab | Task T12 Submission*
