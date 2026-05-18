from fastapi import FastAPI, Request, BackgroundTasks, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
import json
from models import init_db, SessionLocal, DeadLetterQueue, LeadCRM

from tasks import process_lead_task 

app = FastAPI(title="AdiShila Smart Automation Pipeline (ASAP)")

@app.on_event("startup")
def on_startup():
    # Initialize SQLite schema
    init_db()

@app.get("/api/v1/health")
def health_check():
    """
    Observability endpoint: Ensures the API is running and checks DLQ/CRM metrics.
    """
    db: Session = SessionLocal()
    try:
        crm_count = db.query(LeadCRM).count()
        dlq_count = db.query(DeadLetterQueue).count()
        return {
            "status": "healthy",
            "metrics": {
                "total_processed_leads": crm_count,
                "dead_letter_queue_size": dlq_count
            }
        }
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}
    finally:
        db.close()

@app.post("/api/v1/webhook/lead", status_code=status.HTTP_202_ACCEPTED)
async def receive_lead_webhook(request: Request):
    """
    Step 1 & 2: Ingestion and Asynchronous Dispatch.
    Immediately returns 202 Accepted to the caller (e.g., IndiaMART or Landing Page).
    Validation is intentionally skipped here and offloaded to Celery so invalid 
    data can be properly routed to the Dead Letter Queue rather than rejected.
    """
    try:
        payload_dict = await request.json()
    except json.JSONDecodeError:
        payload_dict = {"error": "Invalid JSON format received"}

    # Dispatch to Celery worker (Phase 3 Integration)
    process_lead_task.delay(payload_dict)
    
    print(f"DEBUG: Webhook fired. Fanning out to Celery. Payload: {payload_dict}")
    
    return JSONResponse(
        status_code=status.HTTP_202_ACCEPTED, 
        content={"message": "Lead payload accepted for ASAP back-end processing."}
    )
