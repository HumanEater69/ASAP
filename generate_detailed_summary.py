import os
from fpdf import FPDF


class DetailedPDF(FPDF):
    def header(self):
        # Dark Background
        self.set_fill_color(20, 20, 20)
        self.rect(0, 0, 210, 297, "F")

        # Neon Green Border
        self.set_draw_color(0, 255, 0)
        self.set_line_width(1)
        self.rect(5, 5, 200, 287)

        # Header Title
        self.set_font("Courier", "B", 16)
        self.set_text_color(0, 255, 0)
        self.cell(0, 10, "GO-BRICS: TASK T12 - DETAILED TECHNICAL SUMMARY", 0, 1, "C")
        self.set_font("Courier", "I", 12)
        self.set_text_color(200, 200, 200)
        self.cell(0, 10, "AdiShila Smart Automation Pipeline (ASAP)", 0, 1, "C")
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font("Courier", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}", 0, 0, "C")


def generate_detailed_summary():
    pdf = DetailedPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # --- 1. EXECUTIVE SUMMARY ---
    pdf.set_fill_color(30, 35, 45)
    pdf.set_text_color(255, 204, 0)  # Neon Yellow
    pdf.set_font("Courier", "B", 12)
    pdf.cell(0, 8, " 1. EXECUTIVE SUMMARY & BUSINESS VALUE", 0, 1, "L", fill=True)

    pdf.set_text_color(220, 220, 220)
    pdf.set_font("Courier", size=10)
    pdf.multi_cell(
        0,
        6,
        "The ASAP system is an enterprise-ready, low-latency B2B lead ingestion and routing engine. Designed for the Go-Brics Shopping Market automation, it isolates webhook ingestion from heavy processing via asynchronous task queues. It guarantees zero data loss and converts noisy lead streams into high-fidelity, actionable alerts suitable for high-volume sales teams.",
    )
    pdf.ln(6)

    # --- 2. ARCHITECTURE & TECH STACK ---
    pdf.set_fill_color(30, 35, 45)
    pdf.set_font("Courier", "B", 12)
    pdf.set_text_color(0, 200, 255)  # Cyan
    pdf.cell(0, 8, " 2. CORE ARCHITECTURE & TECH STACK", 0, 1, "L", fill=True)

    pdf.set_text_color(220, 220, 220)
    pdf.set_font("Courier", size=10)
    stack_info = (
        " -> FastAPI: Provides non-blocking API endpoints returning instant 202 Accepted.\n"
        " -> Celery & Redis: Handles background task execution, preventing API timeouts.\n"
        " -> Pydantic V2: Enforces strict data contracts (E.164 phone validation, SKUs).\n"
        " -> SQLite (SQLAlchemy): Persistent CRM storage and Dead Letter Queue (DLQ).\n"
        " -> n8n Cloud: Low-code integration layer for fan-out (Slack, Email, SMS, CRM syncing).\n"
    )
    pdf.multi_cell(0, 6, stack_info)
    pdf.ln(6)

    # --- 3. END-TO-END CONTROL FLOW ---
    pdf.set_fill_color(30, 35, 45)
    pdf.set_font("Courier", "B", 12)
    pdf.set_text_color(0, 255, 0)  # Green
    pdf.cell(0, 8, " 3. END-TO-END CONTROL FLOW", 0, 1, "L", fill=True)

    pdf.set_text_color(220, 220, 220)
    pdf.set_font("Courier", size=10)
    flow_info = (
        " Step 1: Webhook payload is received by the FastAPI Ingestion Gateway.\n"
        " Step 2: Payload schema is evaluated. Invalid payloads route to DLQ mapping.\n"
        " Step 3: Validated payloads are committed to the Redis broker for Celery.\n"
        " Step 4: The LLM Scoring Engine processes the lead to determine intent & score.\n"
        " Step 5: Processed Lead is committed to SQLite CRM storage permanently.\n"
        " Step 6: Targeted webhook fires to n8n. If n8n fails, task retries via exponential backoff.\n"
    )
    pdf.multi_cell(0, 6, flow_info)
    pdf.ln(6)

    # --- 4. DATA SECURITY & DLQ ---
    pdf.set_fill_color(30, 35, 45)
    pdf.set_font("Courier", "B", 12)
    pdf.set_text_color(200, 150, 255)  # Purple
    pdf.cell(
        0,
        8,
        " 4. AEROSPACE-GRADE SECURITY & DEAD LETTER QUEUE (DLQ)",
        0,
        1,
        "L",
        fill=True,
    )

    pdf.set_text_color(220, 220, 220)
    pdf.set_font("Courier", size=10)
    dlq_info = (
        "Zero-Loss Strategy: A crucial element of the architecture is the DLQ. Malformed payloads are saved to the DLQ instead of crashing the API.\n\n"
        "Aerospace-Grade Payload Protection: To guarantee data integrity during internal and external webhooks (e.g. to n8n), payloads are fully encrypted using AES-128-CBC and strictly signed via HMAC-SHA256. If man-in-the-middle attacks occur, the signature drops the payload, ensuring absolute zero-tampering guarantees.\n"
    )
    pdf.multi_cell(0, 6, dlq_info)
    pdf.ln(6)

    # --- 5. MARKET READINESS ---
    pdf.set_fill_color(30, 35, 45)
    pdf.set_font("Courier", "B", 12)
    pdf.set_text_color(255, 100, 100)  # Neon Pink
    pdf.cell(0, 8, " 5. MARKET READINESS STATUS", 0, 1, "L", fill=True)

    pdf.set_text_color(220, 220, 220)
    pdf.set_font("Courier", "B", 10)
    market_info = (
        " [ ACTIVATION STATUS: 100% PRODUCTION READY ]\n\n"
        " [OK] Asynchronous Ingestion (Scale to thousands of RPS without blocking)\n"
        " [OK] Intelligent Routing (LLM scoring automatically isolates Hot Leads)\n"
        " [OK] Fault Tolerance (Exponential Backoff, Retries, DLQ isolation)\n"
        " [OK] Multi-Channel Alerting (n8n Cloud Webhook mapping verified)\n"
        " [OK] Aerospace-Grade Cryptography (AES & HMAC Payload Verification)\n"
    )
    pdf.multi_cell(0, 6, market_info)

    # Save
    pdf.output("ASAP_Detailed_Summary.pdf")


if __name__ == "__main__":
    # Ensure correct encoding processing context
    os.environ["PYTHONIOENCODING"] = "utf-8"
    generate_detailed_summary()
    print("PDF Successfully Generated: ASAP_Detailed_Summary.pdf")
