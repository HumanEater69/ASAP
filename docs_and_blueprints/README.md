# AdiShila Smart Automation Pipeline (ASAP)

## Project Overview
This repository contains the backend codebase for **TASK_T12: Custom Automation Workflow Built**. 
The AdiShila Smart Automation Pipeline (ASAP) is a production-grade, asynchronous automation backend designed to ingest B2B leads, enrich them using simulated LLM scoring, and orchestrate them based on dynamic intent and order value. 

## Tech Stack
- **API Framework:** FastAPI
- **Task Queue:** Celery 
- **Validation:** Pydantic V2
- **Database:** SQLite (via SQLAlchemy ORM)
- **Visual Orchestration:** n8n Cloud Webhooks

## The 5-Step Smart Architecture
1. **Asynchronous Ingestion:** FastAPI endpoint (`/api/v1/webhook/lead`) immediately returns a `202 Accepted` to prevent upstream timeouts, routing the payload to Celery.
2. **Schema Validation:** Strict Pydantic models validate incoming structured data. 
3. **Dead Letter Queue (Edge Case Handling):** Malformed payloads (invalid emails, unauthorized SKUs) trigger an exception but do not crash the system. They are dynamically routed to a `dead_letter_queue` database table for Ops review.
4. **LLM Enrichment "Brain":** Valid leads are passed to the `LLMScorer`, which simulates intent (`HOT`, `WARM`, `COLD`) and persona extraction. Values are calculated utilizing a wholesale pricing matrix. 
5. **Smart Fan-Out (n8n Integration):** If an order value exceeds ₹50,000 OR the intent is marked as `HOT`, ASAP connects to **n8n Cloud** via an HTTP Webhook. n8n then handles the visual routing (Slack, WhatsApp).

## How to Run it
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the 72-Hour Test Simulation (Mocking the pipeline & generating DLQ events):
   ```bash
   python test_runner.py
   ```
3. Check the Dead Letter Queue / CRM Tables in your local SQLite viewer. 
