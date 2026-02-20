from typing import List, Optional
from openai import OpenAI
from app.config.settings import settings
from app.core.models import Intent, QuotationItem
import json
import logging

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self):
        self.provider = settings.LLM_PROVIDER
        self.client = None
        if self.provider == "openai" and settings.OPENAI_API_KEY:
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)

    def classify_intent(self, user_message: str) -> Intent:
        if not self.client:
            logger.warning("LLM client not initialized.")
            return Intent.UNKNOWN
        
        valid_intents = [i.value for i in Intent if i != Intent.UNKNOWN]
        prompt = f"""
        Classify the message into one of: {', '.join(valid_intents)}.
        Return strict JSON: {{"intent": "INTENT_NAME"}}
        
        Message: "{user_message}"
        """

        try:
            response = self.client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"}
            )
            content = response.choices[0].message.content
            data = json.loads(content)
            intent_str = data.get("intent", "UNKNOWN")
            
            # Map string back to Enum
            try:
                return Intent(intent_str)
            except ValueError:
                return Intent.UNKNOWN
                
        except Exception as e:
            logger.error(f"LLM Classification Error: {e}")
            return Intent.UNKNOWN

    def answer_faq(self, question: str, context_text: str) -> Optional[str]:
        if not self.client:
            return None
            
        prompt = f"""
        You are a helpful assistant for a shop.
        Use ONLY the provided context to answer the question.
        If the answer is not in the context, reply exactly "NOT_FOUND".
        
        Context:
        {context_text}
        
        Question: {question}
        """

        try:
            response = self.client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=[{"role": "user", "content": prompt}]
            )
            answer = response.choices[0].message.content.strip()
            if "NOT_FOUND" in answer:
                return None
            return answer
        except Exception as e:
            logger.error(f"LLM FAQ Error: {e}")
            return None

    def extract_items(self, text: str) -> List[QuotationItem]:
        if not self.client:
            return []
            
        prompt = f"""
        Extract items for a quotation from the text.
        Return a JSON object with a key "items" which is a list of objects.
        Each object must have:
        - "name": string (product name)
        - "quantity": integer or null if not specified
        
        Text: "{text}"
        """

        try:
            response = self.client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"}
            )
            content = response.choices[0].message.content
            data = json.loads(content)
            
            items_data = data.get("items", [])
            items = []
            for item in items_data:
                items.append(QuotationItem(name=item.get("name"), quantity=item.get("quantity")))
            return items
        except Exception as e:
            logger.error(f"LLM Extraction Error: {e}")
            return []

llm_service = LLMService()
