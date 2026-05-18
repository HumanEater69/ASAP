# 🚀 AdiShila Smart Automation Pipeline (ASAP)
**Advanced Sales Automation & AI Routing Engine for Go-Brics**

## 📌 Executive Overview
The **AdiShila Smart Automation Pipeline (ASAP)** is an elite, multi-step asynchronous backend automation engine built to ingest B2B leads from external sources (IndiaMART, Landing Pages, Shopify) and route them to internal sales teams. 

Designed for high-scale environments, it isolates webhook ingestion from heavy database/AI processing via Celery queues, mathematically verifies incoming data, computes AI-driven purchase intent, and securely routes hot leads to **n8n Cloud** using DoDI-level cryptographic locking.

---

## 🌟 Elite Architecture & Features

### 1. ⚡ Zero-Latency Ingestion (FastAPI)
The entry point is a highly optimized FastAPI endpoint that immediately returns a `202 Accepted` to upstream applications (like Shopify or IndiaMART). This prevents upstream webhook timeouts during massive traffic spikes. 

### 2. 🚷 Zero Data Loss (Dead Letter Queue - DLQ)
Instead of the API crashing upon receiving malformed JSON (e.g., missing emails, bad SKU names), **Pydantic V2** intercepts the payload and writes the broken JSON directly to a **Dead Letter Queue (DLQ)** database table. Operations teams can review and manually salvage these leads.

### 3. 🧠 AI Intent Scorer & Generative Sales Writer
Every lead is parsed by an advanced semantic AI module that:
*   **Scores Intent:** Classifies the lead as `HOT`, `WARM`, or `COLD` based on keyword linguistics.
*   **Identifies Personas:** Classifies the buyer (e.g., *Vastu Consultant, Corporate Gifting*).
*   **Generates Outreach:** Dynamically authors a hyper-personalized email/WhatsApp draft specifically tailored to the customer's exact inquiry and predicted persona.

### 4. 🛡️ Aerospace-Grade Payload Security (HMAC-SHA256)
All webhooks triggered from this backend to the `n8n` cloud fan-out are protected by **Aerospace-Grade HMAC-SHA256 Cryptographic Signatures**. This prevents Man-in-the-Middle (MITM) tampering, ensuring that the lead data cannot be intercepted or altered on the open web.

### 5. 🔁 Fault-Tolerant Fan-Out (Celery + n8n)
If the n8n automation server crashes or is unavailable, the **Celery Background Worker** executes an Exponential Backoff strategy—automatically retrying the transmission in increasing intervals until it succeeds, guaranteeing zero dropped notifications.

---

## 📂 Repository Structure
```text
📦 task_t12_automation
 ┣ 📂 docs_and_blueprints      # Architectural diagrams & n8n export JSONs
 ┣ 📂 exports_and_proofs       # 72-hour execution logs & PDF summaries
 ┣ 📜 main.py                  # FastAPI Ingestion Gateway
 ┣ 📜 tasks.py                 # Celery Worker Logic & Webhook Push
 ┣ 📜 models.py                # SQLAlchemy ORM Models & Pydantic Validation
 ┣ 📜 llm_scorer.py            # AI Engine (Intent + Generative Responses)
 ┣ 📜 security_layer.py        # HMAC-SHA256 Cryptography Module
 ┣ 📜 test_runner.py           # 72-Hour Load Simulation Script
 ┣ 📜 adishila_crm.db          # Local SQLite Database (CRM + DLQ)
 ┗ 📜 README.md                # Supreme Documentation (You are here)
```

---

## 🚀 How to Run Locally

**1. Install Dependencies:**
```bash
pip install fastapi "uvicorn[standard]" celery redis pydantic sqlalchemy requests cryptography fpdf
```

**2. Start Redis (Message Broker):**
*(Requires Redis installed via Docker or WSL)*
```bash
redis-server
```

**3. Boot the Celery Queue Processor:**
```bash
celery -A tasks.celery_app worker --loglevel=info
```

**4. Boot the FastAPI Server:**
```bash
uvicorn main:app --reload --port 8000
```

*Built with absolute precision for the Go-Brics Business Lab (Task T12).*
