import asyncio
from fastapi.testclient import TestClient
from main import app
import time

# Create a test client to simulate real HTTP traffic to our FastAPI app
client = TestClient(app)

def run_live_http_simulation():
    print("==========================================================")
    print(" 🌐 LIVE API MODE SIMULATION (Hitting FastAPI Webhook)")
    print("==========================================================\n")
    
    # We are overriding the Celery .delay() mock temporarily to run in the same thread 
    # just so we can see the exact output without needing a Redis server running.
    # In main.py, we'll patch it for this test.
    from tasks import process_lead_task
    import main
    
    # Quick patch to bypass Redis for the live terminal demo
    async def mock_receive_lead_webhook(request):
        try:
            payload_dict = await request.json()
        except Exception:
            payload_dict = {}
        
        print(f"\n[FastAPI] 📥 Request Received at /api/v1/webhook/lead")
        print(f"[FastAPI] 📤 Immediately responding with 202 Accepted...")
        
        # Run the celery task logic synchronously for the demo
        process_lead_task(payload_dict)
        
        from fastapi.responses import JSONResponse
        return JSONResponse(status_code=202, content={"message": "Accepted"})

    main.receive_lead_webhook = mock_receive_lead_webhook
    app.router.routes[1].endpoint = mock_receive_lead_webhook # patch the route
    
    # --- 1. MOCKING AN INDIAMART HOT LEAD ---
    hot_lead = {
        "customer_name": "Vikram Patel",
        "company": "Spiritual Stones Inc.",
        "email": "vikram@example.com",
        "phone": "+919999999999",
        "sku": "KALI_YUGA_LINGAM",
        "quantity": 40,
        "inquiry_notes": "Urgent requirement for bulk buy!"
    }
    
    print("--> 🖥️ Client (IndiaMART): Sending POST request to webhook...")
    response = client.post("/api/v1/webhook/lead", json=hot_lead)
    print(f"--> 🖥️ Client (IndiaMART): Received Status {response.status_code} - {response.json()}")
    time.sleep(2)
    
    # --- 2. MOCKING A BROKEN LEAD (Missing Email & Bad SKU) ---
    print("\n--> 🖥️ Client (Landing Page): Sending malformed POST request...")
    bad_lead = {
        "customer_name": "Anonymous",
        "company": "Unknown",
        "email": "not-an-email",
        "phone": "00",
        "sku": "INVALID_STONE",
        "quantity": 1,
        "inquiry_notes": "Just looking" # Missing fields and bad SKU
    }
    
    response = client.post("/api/v1/webhook/lead", json=bad_lead)
    print(f"--> 🖥️ Client (Landing Page): Received Status {response.status_code} - {response.json()}")
    
    print("\n==========================================================")
    print(" ✅ LIVE SIMULATION COMPLETE")
    print("==========================================================")

if __name__ == "__main__":
    run_live_http_simulation()