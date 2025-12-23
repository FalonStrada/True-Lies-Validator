"""
Simple Customer Service Chatbot
================================
Chatbot básico de atención al cliente.

Uso:
    python simple_chatbot.py
"""

import random
from typing import Optional


class SimpleCustomerBot:
    """Chatbot simple de atención al cliente."""
    
    def __init__(self, seed: Optional[int] = None):
        if seed is not None:
            random.seed(seed)
    
    def respond(self, user_input: str) -> str:
        """Responde a mensajes del usuario."""
        user_lower = user_input.lower()
        
        # Saludos
        if any(w in user_lower for w in ["hola", "hi", "buenos"]):
            return random.choice([
                "¡Hola! ¿Cómo puedo ayudarte?",
                "Hola, ¿en qué puedo asistirte?",
                "¡Bienvenido! ¿Qué necesitas?",
            ])
        
        # Preguntas sobre órdenes
        elif any(w in user_lower for w in ["orden", "order", "pedido"]):
            return random.choice([
                "¿Cuál es tu número de orden?",
                "Dime el número de orden y te ayudaré.",
                "¿Qué orden necesitas?",
            ])
        
        # Preguntas sobre devoluciones
        elif any(w in user_lower for w in ["devolver", "return", "cambio"]):
            return random.choice([
                "Las devoluciones se aceptan en 30 días. ¿Cuál es tu orden?",
                "Puedo ayudarte con una devolución. ¿Cuál es tu número?",
                "¿Qué producto quieres devolver?",
            ])
        
        # Preguntas sobre facturación
        elif any(w in user_lower for w in ["factura", "invoice", "billing"]):
            return random.choice([
                "¿Cuál es tu email para buscar tu factura?",
                "Dime tu email y te envío la factura.",
                "¿Cuál es tu dirección de email?",
            ])
        
        # Preguntas sobre el bot
        elif any(w in user_lower for w in ["quién eres", "nombre", "who are you"]):
            return "Soy un asistente de atención al cliente. ¿Cómo puedo ayudarte?"
        
        # Respuesta genérica
        else:
            return random.choice([
                "No entiendo bien. ¿Puedes reformular?",
                "¿Podrías ser más específico?",
                "¿Hay algo en lo que pueda ayudarte?",
            ])


if __name__ == "__main__":
    print("="*60)
    print("SIMPLE CUSTOMER SERVICE BOT")
    print("="*60)
    
    bot = SimpleCustomerBot()
    
    test_messages = [
        "¡Hola!",
        "¿Cuál es el estado de mi orden?",
        "Quiero devolver un producto",
        "¿Cómo obtengo una factura?",
        "¿Quién eres?",
    ]
    
    print("\nEjemplos de conversación:\n")
    for msg in test_messages:
        response = bot.respond(msg)
        print(f"Usuario: {msg}")
        print(f"Bot: {response}\n")
    
    print("="*60)
