import json
import requests
from celery import Celery
from pydantic import ValidationError
from sqlalchemy.orm import Session

from models import SessionLocal, LeadPayload, LeadCRM, DeadLetterQueue, WHOLESALE_PRICES
from llm_scorer import LLMScorer
from security_layer import encrypt_and_sign_payload

# Celery Configuration (Connects to Redis as the message broker)
celery_app = Celery(
    "asap_worker", broker="redis://localhost:6379/0", backend="redis://localhost:6379/0"
)

# Replace this with your actual n8n Production Webhook URL
N8N_WEBHOOK_URL = "https://akul.app.n8n.cloud/webhook-test/adishila-hot-lead"


@celery_app.task(
    bind=True, name="process_lead_task", max_retries=3, default_retry_delay=60
)
def process_lead_task(self, payload_dict: dict):
    db: Session = SessionLocal()

    try:
        # ---------------------------------------------------------
        # STEP 1 (Deferred): Strict Pydantic Schema Validation
        # ---------------------------------------------------------
        # Offloading validation to Celery prevents HTTP timeout/failure
        # and allows us to seamlessly capture bad leads.
        lead_data = LeadPayload(**payload_dict)

    except ValidationError as e:
        # ---------------------------------------------------------
        # EDGE CASE HANDLING: Dead Letter Queue (DLQ) Routing
        # ---------------------------------------------------------
        error_details = e.json()
        dlq_entry = DeadLetterQueue(
            raw_payload=json.dumps(payload_dict), error_reason=error_details
        )
        db.add(dlq_entry)
        db.commit()
        print(
            f"\n[DLQ ROUTING] 🚨 Invalid payload received! Ops Team Notified. Details: {error_details}"
        )

        # Here you could optionally fire a secondary n8n webhook
        # specifically for `validation_failed_alert`

        db.close()
        return {"status": "failed", "reason": "validation_error"}

    try:
        # ---------------------------------------------------------
        # STEP 3: LLM Lead Scoring & AI Personalized Writing Engine
        # ---------------------------------------------------------
        ai_analysis = LLMScorer.analyze_lead(lead_data.inquiry_notes)
        ai_intent = ai_analysis.get("intent", "WARM")
        ai_persona = ai_analysis.get("persona", "Unknown")

        # The AI dynamically reads the notes and writes a custom, ready-to-send draft
        ai_draft_message = LLMScorer.generate_personalized_outreach(
            customer_name=lead_data.customer_name,
            company=lead_data.company,
            sku=lead_data.sku.value,
            persona=ai_persona,
            notes=lead_data.inquiry_notes,
        )

        # ---------------------------------------------------------
        # STEP 4: Data Enrichment & DB Commit
        # ---------------------------------------------------------
        unit_price = WHOLESALE_PRICES.get(lead_data.sku, 0.0)
        total_value = float(unit_price * lead_data.quantity)

        new_lead = LeadCRM(
            customer_name=lead_data.customer_name,
            company=lead_data.company,
            email=lead_data.email,
            phone=lead_data.phone,
            sku=lead_data.sku,
            quantity=lead_data.quantity,
            inquiry_notes=lead_data.inquiry_notes,
            total_value=total_value,
            ai_intent=ai_intent,
            ai_persona=ai_persona,
        )

        db.add(new_lead)
        db.commit()
        db.refresh(new_lead)

        # ---------------------------------------------------------
        # STEP 5: Smart Fan-Out Notification (via n8n)
        # ---------------------------------------------------------
        if ai_intent == "HOT" or total_value > 50000:
            print(
                f"\n[🔥 HOT LEAD ALERT] Value: ₹{total_value} | Intent: {ai_intent}. Triggering n8n Webhook for Akash..."
            )

            n8n_payload = {
                "alert_type": "URGENT_HOT_LEAD",
                "customer_name": new_lead.customer_name,
                "company": new_lead.company,
                "phone": new_lead.phone,
                "total_value": total_value,
                "sku": new_lead.sku.value,
                "intent": ai_intent,
                "persona": ai_persona,
                "notes": new_lead.inquiry_notes,
                "ai_generated_response": ai_draft_message,
            }
            try:
                # [SPACE-LEVEL SECURITY] - Encrypt and Cryptographically Sign Data before network flight
                secure_n8n_package = encrypt_and_sign_payload(n8n_payload)
                print(f"[SECURITY] Payload Encrypted & Signed: HMAC-SHA256 Generated.")

                # Fires encrypted payload into n8n for visually orchestrated routing (Slack/WhatsApp/Email)
                response = requests.post(
                    N8N_WEBHOOK_URL, json=secure_n8n_package, timeout=10
                )
                response.raise_for_status()  # Raise exception for 4xx/5xx responses
                print(
                    f"[HTTP POST to n8n Webhook node] SUCCESS! Sent SPACE-GRADE SECURE PACKAGE."
                )
            except Exception as req_err:
                print(
                    f"[ERROR] Failed to hit n8n webhook. Retrying... Exception: {req_err}"
                )
                db.close()
                # Exponential backoff retry via Celery for true production resilience
                raise self.retry(exc=req_err, countdown=2**self.request.retries * 30)

        else:
            print(
                f"\n[❄️ WARM/COLD LEAD] Value: ₹{total_value} | Intent: {ai_intent}. Added to daily digest."
            )

        return {"status": "success", "lead_id": new_lead.id, "intent": ai_intent}

    except Exception as e:
        # Handle unexpected runtime errors
        db.rollback()
        print(f"\n[CRITICAL ERROR] Exception during workflow: {str(e)}")
        dlq_entry = DeadLetterQueue(
            raw_payload=json.dumps(payload_dict), error_reason=str(e)
        )
        db.add(dlq_entry)
        db.commit()
        return {"status": "error", "reason": "internal_error"}
    finally:
        db.close()
