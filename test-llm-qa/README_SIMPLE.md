# 🎯 Customer Service Testing Framework

Framework simple de testing basado en **True Lies Validator**.

**Filosofía**: No inventar la rueda. Usar True Lies como fue diseñado.

## 📁 Estructura

```
test-llm-qa/
├── simple_chatbot.py       # Tu chatbot
├── simple_tests.py         # Tus tests
└── README_SIMPLE.md        # Este archivo
```

## 🚀 Inicio Rápido

### 1. Ver el Chatbot

```bash
python simple_chatbot.py
```

### 2. Ejecutar Tests

```bash
python simple_tests.py
```

## 📊 Cómo Funciona

### Paso 1: Crear un Chatbot

```python
# simple_chatbot.py
class SimpleCustomerBot:
    def respond(self, user_input: str) -> str:
        # Tu lógica aquí
        pass
```

### Paso 2: Crear Tests

```python
# simple_tests.py
from true_lies import ConversationValidator
from simple_chatbot import SimpleCustomerBot

validador = ConversationValidator()
bot = SimpleCustomerBot()

# Test
validador.add_turn_and_report(
    user_input="¡Hola!",
    bot_response=bot.respond("¡Hola!"),
    expected_facts={'greeting': 'hola'},
    title="TEST 1 - Responde a saludos"
)
```

### Paso 3: Definir Parámetros

En `expected_facts` defines qué validar:

```python
expected_facts = {
    'greeting': 'hola',           # ¿Saluda?
    'topic': 'orden',             # ¿Entiende órdenes?
    'order_number': 'ORD-001',    # ¿Recuerda el número?
    'bot_type': 'asistente',      # ¿Se identifica?
}
```

## ✅ Tests Incluidos

| Test   | Descripción             | Parámetro         |
| ------ | ----------------------- | ----------------- |
| TEST 1 | ¿Responde a saludos?    | `greeting`        |
| TEST 2 | ¿Entiende órdenes?      | `topic: orden`    |
| TEST 3 | ¿Entiende devoluciones? | `topic: devolver` |
| TEST 4 | ¿Entiende facturación?  | `topic: factura`  |
| TEST 5 | ¿Se identifica?         | `bot_type`        |

## 🔧 Personalización

### Agregar un Nuevo Test

```python
# En simple_tests.py
user_msg = "Tu pregunta"
bot_response = bot.respond(user_msg)

validador.add_turn_and_report(
    user_input=user_msg,
    bot_response=bot_response,
    expected_facts={'tu_parametro': 'valor'},
    title="TEST X - Tu descripción"
)
```

### Modificar el Chatbot

```python
# En simple_chatbot.py
def respond(self, user_input: str) -> str:
    user_lower = user_input.lower()

    if "tu_palabra_clave" in user_lower:
        return "Tu respuesta"

    return "Respuesta genérica"
```

## 📈 Interpretación de Resultados

True Lies te dirá:

```
➕ TEST 1 - Responde a saludos
👤 User: ¡Hola!
🤖 Bot: ¡Bienvenido! ¿Qué necesitas?
📋 Expected facts: {'greeting': 'hola'}
📊 Extracted facts: 1 total
```

**Significa**:

- ✅ True Lies encontró el hecho esperado
- 📊 Extrajo 1 hecho de la respuesta

## 💡 Casos de Uso

### Caso 1: Validar tu Chatbot Real

Reemplaza `SimpleCustomerBot` con tu chatbot:

```python
from mi_chatbot import MiChatbot

bot = MiChatbot()
validador.add_turn_and_report(
    user_input="Hola",
    bot_response=bot.respond("Hola"),
    expected_facts={'greeting': 'hola'},
    title="Mi Test"
)
```

### Caso 2: Probar Múltiples Veces

```python
for i in range(5):
    bot = SimpleCustomerBot(seed=None)  # Sin seed = respuestas variadas
    response = bot.respond("¿Hola?")
    validador.add_turn_and_report(
        user_input="¿Hola?",
        bot_response=response,
        expected_facts={'greeting': 'hola'},
        title=f"TEST {i+1}"
    )
```

### Caso 3: Conversación Multi-Turno

```python
bot = SimpleCustomerBot()

# Turno 1
bot.respond("Hola, me llamo Juan")

# Turno 2
bot.respond("¿Cuál es mi nombre?")

# Validar que recuerda
validador.add_turn_and_report(
    user_input="¿Cuál es mi nombre?",
    bot_response=bot.respond("¿Cuál es mi nombre?"),
    expected_facts={'customer_name': 'Juan'},
    title="TEST - Recuerda nombre"
)
```

## 📚 Recursos

- **True Lies Docs**: Revisa `primer_test.py` en este proyecto
- **Ejemplos**: Ver `simple_tests.py`
- **Estructura**: Ver `simple_chatbot.py`

## 🎯 Flujo de Trabajo

```
1. Editar chatbot
   ↓
2. Ejecutar: python simple_chatbot.py
   ↓
3. Editar tests
   ↓
4. Ejecutar: python simple_tests.py
   ↓
5. Revisar resultados
   ↓
6. Repetir
```

## ✨ Ventajas

✅ **Simple** - Solo lo necesario  
✅ **Directo** - Sigue True Lies  
✅ **Flexible** - Defines tus tests  
✅ **Escalable** - Agrega tests fácilmente  
✅ **Claro** - Sin sobre-ingeniería

## 🚀 Próximos Pasos

1. Ejecuta `python simple_chatbot.py`
2. Ejecuta `python simple_tests.py`
3. Personaliza según tus necesidades
4. Agrega más tests

---

**Versión**: 1.0  
**Basado en**: True Lies Validator  
**Estado**: ✅ Listo para usar
