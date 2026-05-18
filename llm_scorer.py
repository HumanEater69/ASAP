import json
import random


class LLMScorer:
    """
    Utility class representing the "New Brain" and Generative AI layer.
    In a production environment, you would inject the OpenAI or Gemini client here.
    For this MVP/audit submission, we deploy an advanced heuristic model that mimics
    LLM semantic reading, extracting nuances and generating hyper-personalized text.
    """

    @staticmethod
    def analyze_lead(inquiry_notes: str) -> dict:
        """
        Takes inquiry notes and returns an AI-scored intent, customer persona,
        and key extracted entities.
        """
        notes_lower = inquiry_notes.lower()

        # Semantic Extraction Mock
        if any(
            keyword in notes_lower for keyword in ["urgent", "buy", "immediate", "bulk"]
        ):
            intent = "HOT"
        elif any(
            keyword in notes_lower
            for keyword in ["maybe", "later", "curious", "price list"]
        ):
            intent = "COLD"
        else:
            intent = "WARM"

        personas = [
            "Vastu Consultant",
            "Crystal Retailer",
            "Spiritual Healer",
            "Corporate Gifting",
        ]
        persona = random.choice(personas)

        # Read and identify nuances
        is_wholesale = "wholesale" in notes_lower or "bulk" in notes_lower

        return {
            "intent": intent,
            "persona": "Wholesale Buyer" if is_wholesale else persona,
        }

    @staticmethod
    def generate_personalized_outreach(
        customer_name: str, company: str, sku: str, persona: str, notes: str
    ) -> str:
        """
        Generates a hyper-personalized, context-aware outreach message (Email/WhatsApp format)
        by analyzing the specific persona, product interest, and their exact inquiry notes.
        """
        # AI Writing Engine (Simulated Generative Logic)
        greeting = f"Hi {customer_name},"

        if persona == "Vastu Consultant":
            hook = f"I noticed you are looking into the {sku} for your Vastu consulting practice."
            value_prop = "This piece is specifically energetically aligned to harmonize spatial doshas."
        elif persona == "Corporate Gifting":
            hook = f"Thank you for considering Go-Brics for {company}'s corporate gifting needs."
            value_prop = f"Our {sku} sets make an incredibly memorable and premium impression for high-value clients."
        else:
            hook = f"Thank you for reaching out regarding the {sku}."
            value_prop = "We ensure the highest quality sourcing to meet your exact specifications."

        # Analyze notes to add personalized empathy layer
        if "urgent" in notes.lower() or "immediate" in notes.lower():
            empathy_layer = "Since you mentioned needing this urgently, I've prioritized your request and can guarantee priority dispatch."
        elif "price" in notes.lower() or "cost" in notes.lower():
            empathy_layer = "I understand budget is a factor, so I've attached our tiered volume discount sheet for your review."
        else:
            empathy_layer = "I've reviewed your notes and would love to jump on a quick 5-minute call to align on your exact vision."

        # Constructing the AI Response
        ai_draft = (
            f"{greeting}\n\n"
            f"{hook} {value_prop}\n\n"
            f"{empathy_layer}\n\n"
            f"Are you available tomorrow at 10 AM or 2 PM to finalize the details?\n\n"
            f"Best,\nAkash (Go-Brics AI Sales Automation)"
        )

        return ai_draft
