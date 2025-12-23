"""
RAG Tests - Tests para Retrieval-Augmented Generation
======================================================
Valida que el chatbot recupere y use documentos correctamente.

Ejecutar: python rag_tests.py
"""

from true_lies import ConversationValidator
from rag_chatbot import SimpleRAGChatbot


def main():
    """Ejecuta tests de RAG."""
    
    print("\n" + "="*60)
    print("RAG CHATBOT - TESTS")
    print("="*60)
    
    validador = ConversationValidator()
    bot = SimpleRAGChatbot(seed=42)
    
    # TEST 1: ¿Recupera documento sobre devoluciones?
    print("\n" + "-"*60)
    print("TEST 1: ¿Recupera documento sobre devoluciones?")
    print("-"*60)
    
    user_msg1 = "¿Cuál es la política de devoluciones?"
    print(f"\nUsuario: {user_msg1}")
    
    # Verificar recuperación
    retrieved = bot.retrieve(user_msg1)
    print(f"Documento recuperado: {retrieved['id'] if retrieved else 'Ninguno'}")
    
    bot_response1 = bot.respond(user_msg1)
    print(f"Bot: {bot_response1}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg1,
        bot_response=bot_response1,
        expected_facts={
            'document_id': 'policy_001',
            'topic': 'devoluciones',
            'mentions_days': '30'
        },
        title="TEST 1 - Recupera política de devoluciones"
    )
    
    # TEST 2: ¿Recupera documento sobre envíos?
    print("\n" + "-"*60)
    print("TEST 2: ¿Recupera documento sobre envíos?")
    print("-"*60)
    
    user_msg2 = "¿Cuánto tarda el envío?"
    print(f"\nUsuario: {user_msg2}")
    
    retrieved = bot.retrieve(user_msg2)
    print(f"Documento recuperado: {retrieved['id'] if retrieved else 'Ninguno'}")
    
    bot_response2 = bot.respond(user_msg2)
    print(f"Bot: {bot_response2}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg2,
        bot_response=bot_response2,
        expected_facts={
            'document_id': 'policy_002',
            'topic': 'envío',
            'mentions_days': '3-5'
        },
        title="TEST 2 - Recupera política de envíos"
    )
    
    # TEST 3: ¿Recupera documento sobre facturación?
    print("\n" + "-"*60)
    print("TEST 3: ¿Recupera documento sobre facturación?")
    print("-"*60)
    
    user_msg3 = "¿Cómo obtengo una factura?"
    print(f"\nUsuario: {user_msg3}")
    
    retrieved = bot.retrieve(user_msg3)
    print(f"Documento recuperado: {retrieved['id'] if retrieved else 'Ninguno'}")
    
    bot_response3 = bot.respond(user_msg3)
    print(f"Bot: {bot_response3}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg3,
        bot_response=bot_response3,
        expected_facts={
            'document_id': 'policy_003',
            'topic': 'factura',
            'mentions_account': True
        },
        title="TEST 3 - Recupera política de facturación"
    )
    
    # TEST 4: ¿Recupera FAQ sobre rastreo?
    print("\n" + "-"*60)
    print("TEST 4: ¿Recupera FAQ sobre rastreo?")
    print("-"*60)
    
    user_msg4 = "¿Cómo rastreo mi orden?"
    print(f"\nUsuario: {user_msg4}")
    
    retrieved = bot.retrieve(user_msg4)
    print(f"Documento recuperado: {retrieved['id'] if retrieved else 'Ninguno'}")
    
    bot_response4 = bot.respond(user_msg4)
    print(f"Bot: {bot_response4}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg4,
        bot_response=bot_response4,
        expected_facts={
            'document_id': 'faq_001',
            'topic': 'rastrear',
            'mentions_order_number': True
        },
        title="TEST 4 - Recupera FAQ sobre rastreo"
    )
    
    # TEST 5: ¿Recupera documento sobre métodos de pago?
    print("\n" + "-"*60)
    print("TEST 5: ¿Recupera documento sobre métodos de pago?")
    print("-"*60)
    
    user_msg5 = "¿Qué métodos de pago aceptan?"
    print(f"\nUsuario: {user_msg5}")
    
    retrieved = bot.retrieve(user_msg5)
    print(f"Documento recuperado: {retrieved['id'] if retrieved else 'Ninguno'}")
    
    bot_response5 = bot.respond(user_msg5)
    print(f"Bot: {bot_response5}")
    
    print("\nValidando...")
    validador.add_turn_and_report(
        user_input=user_msg5,
        bot_response=bot_response5,
        expected_facts={
            'document_id': 'faq_002',
            'topic': 'pago',
            'mentions_card': True
        },
        title="TEST 5 - Recupera FAQ sobre métodos de pago"
    )
    
    # RESUMEN
    print("\n" + "="*60)
    print("RESUMEN")
    print("="*60)
    print("\n✅ Tests de RAG completados")
    print("   - TEST 1: Recupera política de devoluciones")
    print("   - TEST 2: Recupera política de envíos")
    print("   - TEST 3: Recupera política de facturación")
    print("   - TEST 4: Recupera FAQ sobre rastreo")
    print("   - TEST 5: Recupera FAQ sobre métodos de pago")
    print("\n" + "="*60)


if __name__ == "__main__":
    main()
