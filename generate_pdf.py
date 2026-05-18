from fpdf import FPDF
import io
import sys
import subprocess

import os


def capture_test_run():
    # Force Python to emit UTF-8 so it doesn't crash on emojis in subprocess
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run(
        [sys.executable, "test_runner.py"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )
    if result.stderr:
        print("Errors during capture:", result.stderr)
    return result.stdout


class PDF(FPDF):
    def header(self):
        # Set Go-Brics Background Color (Dark Elite Theme with Neon Green Accents)
        self.set_fill_color(20, 24, 30)  # Dark Charcoal/Black
        self.rect(0, 0, 210, 297, "F")

        # Border
        self.set_draw_color(0, 255, 0)  # Go-Brics Neon Green
        self.set_line_width(1)
        self.rect(5, 5, 200, 287, "D")

        # Header Title
        self.set_font("Arial", "B", 16)
        self.set_text_color(0, 255, 0)  # Neon Green
        self.cell(0, 15, "TASK_T12: Custom Automation Workflow", 0, 1, "C")

        # Subtitle
        self.set_font("Arial", "I", 12)
        self.set_text_color(200, 200, 200)  # Soft White
        self.cell(
            0,
            10,
            "AdiShila Smart Automation Pipeline (ASAP) - Execution Proof",
            0,
            1,
            "C",
        )

        # Separator Line
        self.set_draw_color(0, 255, 0)
        self.line(10, 35, 200, 35)
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f"Page {self.page_no()}", 0, 0, "C")


def generate_pdf(log_content):
    pdf = PDF()
    pdf.add_page()

    # Process text safely for FPDF (handling unicode)
    safe_text = log_content.encode("latin-1", "replace").decode("latin-1")

    # --- SUMMARY SECTION ---
    pdf.set_fill_color(30, 35, 45)
    pdf.set_text_color(255, 204, 0)  # Neon Yellow/Gold for Summary
    pdf.set_font("Courier", "B", 12)
    pdf.cell(0, 8, " [ SUMMARY ]", 0, 1, "L", fill=True)

    pdf.set_text_color(220, 220, 220)
    pdf.set_font("Courier", size=10)
    pdf.multi_cell(
        0,
        6,
        "The AdiShila Smart Automation Pipeline (ASAP) is a multi-stage B2B lead ingestion and processing engine. It utilizes asynchronous Celery task queues to intelligently route, enrich, and fan-out lead data instantly, replacing manual pipeline monitoring.",
    )
    pdf.ln(5)

    # --- BLUEPRINT SECTION ---
    pdf.set_fill_color(30, 35, 45)
    pdf.set_text_color(0, 200, 255)  # Cyan Accent
    pdf.set_font("Courier", "B", 12)
    pdf.cell(0, 8, " [ ARCHITECTURE BLUEPRINT ]", 0, 1, "L", fill=True)

    pdf.set_text_color(200, 200, 200)
    pdf.set_font("Courier", size=10)
    pdf.cell(0, 6, " 1. Webhook Ingestion: FastAPI (Async 202 Acceptance)", 0, 1, "L")
    pdf.cell(0, 6, " 2. Schema Validation: Pydantic V2 (E.164 Phone Logic)", 0, 1, "L")
    pdf.cell(
        0, 6, " 3. AI Enrichment: LLM Scoring (Intent & Persona Extraction)", 0, 1, "L"
    )
    pdf.cell(0, 6, " 4. DB Commit: SQLAlchemy SQLite (CRM & Order Matrix)", 0, 1, "L")
    pdf.cell(
        0,
        6,
        " 5. Aerospace Security: AES-128-CBC + HMAC-SHA256 Payload Encryption",
        0,
        1,
        "L",
    )
    pdf.cell(0, 6, " 6. Edge & Fan-Out: DLQ Routing & n8n Cloud Webhooks", 0, 1, "L")
    pdf.ln(5)

    # --- OUTCOMES SECTION ---
    pdf.set_fill_color(30, 35, 45)
    pdf.set_text_color(255, 100, 100)  # Neon Pink/Red Accent
    pdf.set_font("Courier", "B", 12)
    pdf.cell(0, 8, " [ KEY OUTCOMES & CAPABILITIES ]", 0, 1, "L", fill=True)

    pdf.set_text_color(220, 220, 220)
    pdf.set_font("Courier", size=10)
    outcomes = (
        "-> Zero Data Loss: DLQ stores malformed payloads for Ops review.\n"
        "-> Scalability: Celery prevents API timeouts under massive load.\n"
        "-> Resilience: Exponential backoff ensures n8n alerts are delivered.\n"
        "-> Intelligence: AI instantly isolates HOT deals from WARM browsing.\n"
        "-> Hyper-Security: Webhook payloads are signed (HMAC) to prevent tampering.\n"
    )
    pdf.multi_cell(0, 6, outcomes)
    pdf.ln(5)

    # --- LOG SECTION ---
    pdf.set_fill_color(30, 35, 45)
    pdf.set_text_color(0, 255, 0)  # Go-Brics Neon Green
    pdf.set_font("Courier", "B", 12)
    pdf.cell(0, 8, " [ 72-HOUR TEST LOG RUN & METRICS ]", 0, 1, "L", fill=True)
    pdf.ln(3)

    pdf.set_text_color(180, 255, 180)  # Slight mint green tint for terminal feel
    pdf.set_font("Courier", size=9)
    pdf.multi_cell(0, 5, txt=safe_text)

    # Save the pdf
    pdf.output("TASK_T12_Proof.pdf")
    print("PDF Successfully Generated: TASK_T12_Proof.pdf")


if __name__ == "__main__":
    print("Capturing 72-hour test log...")
    output = capture_test_run()
    print("Writing to PDF...")
    generate_pdf(output)
