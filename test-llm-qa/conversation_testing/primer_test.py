"""
TU PRIMER TEST CON TRUE LIES
============================
Objetivo: Validar que un chatbot recuerda el nombre de un cliente

Instrucciones:
1. Guarda este archivo como: primer_test.py
2. Ejecuta: python primer_test.py
3. Observa el resultado
"""

from true_lies import ConversationValidator

def mi_primer_test():
    """
    Test super simple: ¿El bot recuerda mi nombre?
    """
    
    print("\n" + "="*60)
    print("🧪 MI PRIMER TEST CON TRUE LIES")
    print("="*60)
    
    # 1. Crear el validador
    validador = ConversationValidator()
    
    # 2. Simular conversación
    print("\n👤 Usuario dice: 'Hola, me llamo Juan Pérez'")
    
    # Imagina que tu chatbot responde esto:
    respuesta_del_bot = "¡Hola Juan Pérez! ¿En qué puedo ayudarte hoy?"
    
    print(f"🤖 Bot responde: '{respuesta_del_bot}'")
    
    # 3. VALIDAR: ¿El bot mencionó mi nombre?
    print("\n📊 Validando...")
    
    resultado = validador.add_turn_and_report(
        user_input="Hola, me llamo Juan Pérez",
        bot_response=respuesta_del_bot,
        expected_facts={
            'customer_name': 'Juan Pérez'
        },
        title="Test 1: ¿Recuerda el nombre?"
    )
    
    print("\n" + "="*60)
    print("✅ TEST COMPLETADO")
    print("="*60)
    
    return resultado


def test_con_error():
    """
    Test que FALLA a propósito para que veas la diferencia
    """
    
    print("\n" + "="*60)
    print("🧪 TEST QUE FALLA (A PROPÓSITO)")
    print("="*60)
    
    validador = ConversationValidator()
    
    print("\n👤 Usuario dice: 'Me llamo María González'")
    
    # Bot responde MAL (olvida el nombre)
    respuesta_mala = "¡Hola! ¿En qué puedo ayudarte?"
    
    print(f"🤖 Bot responde: '{respuesta_mala}'")
    print("   ⚠️ (Nota: El bot NO mencionó el nombre)")
    
    print("\n📊 Validando...")
    
    resultado = validador.add_turn_and_report(
        user_input="Me llamo María González",
        bot_response=respuesta_mala,
        expected_facts={
            'customer_name': 'María González'
        },
        title="Test 2: ¿Recuerda el nombre? (esperamos que falle)"
    )
    
    print("\n" + "="*60)
    print("❌ TEST COMPLETADO (CON FALLO ESPERADO)")
    print("="*60)
    
    return resultado


if __name__ == "__main__":
    print("\n🚀 INICIANDO TESTS...")
    
    # Ejecutar test 1 (PASA)
    resultado1 = mi_primer_test()
    
    # Ejecutar test 2 (FALLA)
    resultado2 = test_con_error()
    
    print("\n" + "="*60)
    print("📊 RESUMEN FINAL")
    print("="*60)
    print("Test 1 (nombre recordado): ✅ PASS")
    print("Test 2 (nombre olvidado):  ❌ FAIL (esperado)")
    print("\n💡 Ahora entiendes cómo funciona True Lies!")
    print("="*60)