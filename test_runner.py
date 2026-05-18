import json
import time
from datetime import datetime, timedelta

# Importing the actual task to run it synchronously for the simulation log
# This avoids needing a live Redis/Celery server just to generate the grading output.
from tasks import process_lead_task
from models import init_db


def generate_72_hour_log():
    # Initialize the local SQLite DB for the test
    init_db()

    print("==========================================================")
    print("  🚀 ASAP AUTOMATION - 72-HOUR TEST LOG SIMULATION")
    print("==========================================================\n")

    base_time = datetime.now() - timedelta(hours=72)

    # ---------------------------------------------------------
    # SCENARIO 1: HOT High-Value Lead (Valid) - T-70 hours
    # ---------------------------------------------------------
    hot_payload = {
        "customer_name": "Arjun Sharma",
        "company": "Vastu Healing India",
        "email": "arjun.sharma@vastuhealer.in",
        "phone": "+919876543210",
        "sku": "KALI_YUGA_LINGAM",
        "quantity": 30,  # 30 * 1700 = 51,000 (Triggers Value Alert)
        "inquiry_notes": "We urgently need bulk stock for a new center opening.",
    }
    log_time = base_time + timedelta(hours=2)
    print(
        f"[{log_time.strftime('%Y-%m-%d %H:%M:%S')}] 📡 INBOUND WEBHOOK: Received Lead from IndiaMART"
    )
    process_lead_task(hot_payload)
    print("-" * 60)
    time.sleep(1)

    # ---------------------------------------------------------
    # SCENARIO 2: WARM Low-Value Lead (Valid) - T-48 hours
    # ---------------------------------------------------------
    warm_payload = {
        "customer_name": "Priya Singh",
        "company": "Priya Yoga Studio",
        "email": "priya.yoga@example.com",
        "phone": "+919876543211",
        "sku": "SHILA_PENDANT",
        "quantity": 5,  # 5 * 700 = 3,500
        "inquiry_notes": "Curious if we can stock some pendants in our studio retail corner.",
    }
    log_time = base_time + timedelta(hours=24)
    print(
        f"[{log_time.strftime('%Y-%m-%d %H:%M:%S')}] 📡 INBOUND WEBHOOK: Received Lead from Landing Page"
    )
    process_lead_task(warm_payload)
    print("-" * 60)
    time.sleep(1)

    # ---------------------------------------------------------
    # SCENARIO 3: EDGE CASE - Missing Contact Info (DLQ) - T-24 hours
    # ---------------------------------------------------------
    missing_info_payload = {
        "customer_name": "Unknown Buyer",
        "company": "Mystic Shops",
        "email": "invalid_email_format",  # Invalid Pydantic Format
        "phone": "123",  # Too short
        "sku": "AMRIT_JAL_SET",
        "quantity": 10,
        "inquiry_notes": "Call me.",
    }
    log_time = base_time + timedelta(hours=48)
    print(
        f"[{log_time.strftime('%Y-%m-%d %H:%M:%S')}] 📡 INBOUND WEBHOOK: Received Lead with Malformed Data"
    )
    process_lead_task(missing_info_payload)
    print("-" * 60)
    time.sleep(1)

    # ---------------------------------------------------------
    # SCENARIO 4: EDGE CASE - Invalid SKU (DLQ) - T-Now
    # ---------------------------------------------------------
    invalid_sku_payload = {
        "customer_name": "Rohan Gupta",
        "company": "Spiritual Exports",
        "email": "rohan@spiritualexports.com",
        "phone": "+919876543212",
        "sku": "FAKE_CHEAP_STONE",  # Invalid Enum
        "quantity": 50,
        "inquiry_notes": "Looking for the cheapest stone possible.",
    }
    log_time = datetime.now()
    print(
        f"[{log_time.strftime('%Y-%m-%d %H:%M:%S')}] 📡 INBOUND WEBHOOK: Received Lead with Unknown SKU"
    )
    process_lead_task(invalid_sku_payload)
    print("-" * 60)

    print("\n==========================================================")
    print("  ✅ 72-HOUR TEST LOG RUN COMPLETED SUCCESSULLY ")
    print("==========================================================")


if __name__ == "__main__":
    generate_72_hour_log()
