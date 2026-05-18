# AdiShila Smart Automation Pipeline (ASAP)
## 4-Step Async Workflow

```mermaid
graph TD
    A[Incoming Webhook<br/>IndiaMART / Landing Page] -->|JSON Payload| B[FastAPI Endpoint: `/api/v1/webhook/lead`]
    
    B -->|Returns 202 Accepted| C{Celery Dispatch}
    C -->|Async Task| D{Step 1: Pydantic Validation}

    %% Edge Cases
    D -- Invalid Data / Bad SKU --> E[DLQ Routing]
    E --> F[DeadLetterQueue Database]
    F --> G([Alert Ops Team<br/>Manual Review])
    
    %% Happy Path
    D -- Valid Schema --> H[Step 3: LLM Scorer]
    H -->|Intent & Persona| I[Step 4: Data Enrichment]
    I -->|Calculate Total Value| J[(LeadCRM Database)]
    
    J --> K{Step 5: Smart Fan-Out}
    
    K -- Intent == HOT OR<br/>Value > ₹50k --> L[n8n Webhook Node]
    L --> M([URGENT ALERT<br/>Slack / WhatsApp to Akash])
    
    K -- Intent == WARM/COLD --> N[Daily Digest Queue]
```

### Automation Steps Breakdown
1. **Ingestion & Validation:** The FastAPI component acts as a lightning-fast ingestion layer ensuring upstream webhooks don't timeout. Validation strictly enforces Business Rules (SKUs, contact formats) inside the asynchronous Celery pipeline.
2. **Data Enrichment (The LLM Brain):** Raw inquiry notes are sent to an LLM extraction function. It determines the prospect's intent (HOT, WARM, COLD) and identifies their persona (e.g. Vastu Consultant).
3. **Database Commit:** The enriched lead, combined with calculated wholesale values utilizing an internal business matrix, is saved durably to the CRM table using SQLAlchemy ORM.
4. **Smart Notification (n8n Integration):** The workflow leverages logical branching. Routine leads are logged, but High-Value / HOT leads instantly trigger an n8n webhook, acting as the bridge between custom Python backend logic and robust visual communication routing (WhatsApp, Slack, Email).

### Edge Case Handling & DLQ
Incoming corrupt payloads (e.g., misspelled SKUs or maliciously formed JSON missing contact emails) map smoothly into our **Dead Letter Queue (DLQ)** subsystem to ensure zero data loss. Ops teams are flagged so that high-potential inquiries trapped by typos can be rescued manually.
