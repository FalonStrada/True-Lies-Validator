"""
RAG Chatbot - Chatbot con Retrieval-Augmented Generation
=========================================================
Chatbot que recupera documentos de una base de datos.

Características:
- Recupera documentos relevantes
- Genera respuestas basadas en documentos
- Respuestas NO determinísticas
"""

import random
from typing import Optional, List, Dict


class SimpleRAGChatbot:
    """Chatbot simple con RAG."""
    
    def __init__(self, seed: Optional[int] = None):
        if seed is not None:
            random.seed(seed)
        
        # Base de datos de documentos
        self.documents = {
            "policy_001": {
                "title": "Política de Devoluciones",
                "content": "Las devoluciones se aceptan dentro de 30 días. El producto debe estar en perfecto estado.",
                "keywords": ["devolver", "devolución", "devoluciones", "return", "cambio", "política"]
            },
            "policy_002": {
                "title": "Política de Envíos",
                "content": "Enviamos a todo el país. El envío toma 3-5 días hábiles.",
                "keywords": ["envío", "shipping", "entrega", "delivery"]
            },
            "policy_003": {
                "title": "Política de Facturación",
                "content": "Emitimos factura automáticamente. Puedes descargarla desde tu cuenta.",
                "keywords": ["factura", "invoice", "billing", "recibo"]
            },
            "faq_001": {
                "title": "Preguntas Frecuentes",
                "content": "¿Cómo rastrear mi orden? Usa el número de orden en nuestro sitio.",
                "keywords": ["rastrear", "track", "orden", "order", "estado", "status"]
            },
            "faq_002": {
                "title": "Métodos de Pago",
                "content": "Aceptamos tarjeta de crédito, débito y transferencia bancaria.",
                "keywords": ["pago", "payment", "tarjeta", "card", "transferencia"]
            }
        }
        
        self.conversation_history = []
    
    def retrieve(self, query: str) -> Optional[Dict]:
        """Recupera el documento más relevante."""
        query_lower = query.lower()
        
        # Buscar por palabras clave
        best_match = None
        best_score = 0
        
        for doc_id, doc in self.documents.items():
            score = 0
            for keyword in doc['keywords']:
                if keyword in query_lower:
                    score += 1
            
            if score > best_score:
                best_score = score
                best_match = doc_id
        
        if best_match:
            return {
                'id': best_match,
                'title': self.documents[best_match]['title'],
                'content': self.documents[best_match]['content'],
                'relevance_score': best_score
            }
        
        return None
    
    def respond(self, user_input: str) -> str:
        """Genera respuesta usando RAG."""
        self.conversation_history.append({"user": user_input})
        
        # Recuperar documento
        retrieved_doc = self.retrieve(user_input)
        
        if retrieved_doc:
            # Generar respuesta basada en documento
            responses = [
                f"Según nuestra {retrieved_doc['title'].lower()}: {retrieved_doc['content']}",
                f"Basándome en {retrieved_doc['title'].lower()}: {retrieved_doc['content']}",
                f"La respuesta está en {retrieved_doc['title'].lower()}: {retrieved_doc['content']}",
            ]
            response = random.choice(responses)
        else:
            # Respuesta genérica si no encuentra documento
            responses = [
                "No encontré información específica sobre eso. ¿Puedes reformular?",
                "Disculpa, no tengo información sobre ese tema.",
                "¿Hay algo más en lo que pueda ayudarte?",
            ]
            response = random.choice(responses)
        
        self.conversation_history.append({"bot": response})
        return response
    
    def get_history(self) -> List[Dict]:
        """Retorna el historial de conversación."""
        return self.conversation_history
    
    def reset(self):
        """Reinicia el historial."""
        self.conversation_history = []


if __name__ == "__main__":
    print("="*60)
    print("RAG CHATBOT - Demostración")
    print("="*60)
    
    bot = SimpleRAGChatbot()
    
    test_messages = [
        "¿Cuál es la política de devoluciones?",
        "¿Cuánto tarda el envío?",
        "¿Cómo obtengo una factura?",
        "¿Cómo rastreo mi orden?",
        "¿Qué métodos de pago aceptan?",
    ]
    
    print("\nEjemplos de conversación:\n")
    for msg in test_messages:
        response = bot.respond(msg)
        print(f"Usuario: {msg}")
        print(f"Bot: {response}\n")
    
    print("="*60)
