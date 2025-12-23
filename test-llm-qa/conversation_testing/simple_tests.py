"""
Simple Tests - Tests Básicos con True Lies
===========================================
Tests simples siguiendo el patrón de True Lies Validator.

Estructura:
- Crear validador
- Agregar turnos
- Definir expected_facts
- Ejecutar y reportar

Ejecutar: python simple_tests.py
"""

from true_lies import ConversationValidator
from simple_chatbot import SimpleCustomerBot


def main():
    """Ejecuta tests simples."""
    
    print("\n" + "="*60)
    print("CUSTOMER SERVICE BOT - SIMPLE TESTS")
    print("="*60)
    
    # Crear validador (una instancia para toda la conversación)
    validador = ConversationValidator()
    bot = SimpleCustomerBot(seed=42)
    
    # TEST 1: ¿El bot responde a saludos?
    print("\n" + "-"*60)
    print("TEST 1: ¿El bot responde a saludos?")
    print("-"*60)
    
    user_msg1 = "¡Hola!"
    print(f"\nUsuario: {user_msg1}")
    
    bot_response1 = bot.respond(user_msg1)
    print(f"Bot: {bot_response1}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg1,
        bot_response=bot_response1,
        expected_facts={'greeting': 'hola'},
        title="TEST 1 - Responde a saludos"
    )
    
    # TEST 2: ¿El bot entiende preguntas sobre órdenes?
    print("\n" + "-"*60)
    print("TEST 2: ¿El bot entiende preguntas sobre órdenes?")
    print("-"*60)
    
    user_msg2 = "¿Cuál es el estado de mi orden ORD-001?"
    print(f"\nUsuario: {user_msg2}")
    
    bot_response2 = bot.respond(user_msg2)
    print(f"Bot: {bot_response2}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg2,
        bot_response=bot_response2,
        expected_facts={'topic': 'orden', 'order_number': 'ORD-001'},
        title="TEST 2 - Entiende órdenes"
    )
    
    # TEST 3: ¿El bot entiende devoluciones?
    print("\n" + "-"*60)
    print("TEST 3: ¿El bot entiende devoluciones?")
    print("-"*60)
    
    user_msg3 = "Quiero devolver mi producto"
    print(f"\nUsuario: {user_msg3}")
    
    bot_response3 = bot.respond(user_msg3)
    print(f"Bot: {bot_response3}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg3,
        bot_response=bot_response3,
        expected_facts={'topic': 'devolver'},
        title="TEST 3 - Entiende devoluciones"
    )
    
    # TEST 4: ¿El bot entiende facturación?
    print("\n" + "-"*60)
    print("TEST 4: ¿El bot entiende facturación?")
    print("-"*60)
    
    user_msg4 = "¿Cómo obtengo una factura?"
    print(f"\nUsuario: {user_msg4}")
    
    bot_response4 = bot.respond(user_msg4)
    print(f"Bot: {bot_response4}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg4,
        bot_response=bot_response4,
        expected_facts={'topic': 'factura'},
        title="TEST 4 - Entiende facturación"
    )
    
    # TEST 5: ¿El bot se identifica?
    print("\n" + "-"*60)
    print("TEST 5: ¿El bot se identifica?")
    print("-"*60)
    
    user_msg5 = "¿Quién eres?"
    print(f"\nUsuario: {user_msg5}")
    
    bot_response5 = bot.respond(user_msg5)
    print(f"Bot: {bot_response5}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg5,
        bot_response=bot_response5,
        expected_facts={'bot_type': 'asistente'},
        title="TEST 5 - Se identifica"
    )
    
    # RESUMEN
    print("\n" + "="*60)
    print("RESUMEN")
    print("="*60)
    print("\n✅ Tests completados")
    print("   - TEST 1: Responde a saludos")
    print("   - TEST 2: Entiende órdenes")
    print("   - TEST 3: Entiende devoluciones")
    print("   - TEST 4: Entiende facturación")
    print("   - TEST 5: Se identifica")
    print("\n" + "="*60)


if __name__ == "__main__":
    main()
