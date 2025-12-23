# 🤖 Chatbot Testing Framework

Framework centralizado de testing basado en **True Lies Validator**.

Incluye dos tipos de testing:

1. **Conversation Testing** - Valida conversaciones
2. **RAG Testing** - Valida recuperación de documentos

## 📁 Estructura

```
test-llm-qa/
├── conversation_testing/
│   ├── simple_chatbot.py    # Chatbot de atención al cliente
│   ├── simple_tests.py      # Tests de conversación (5 tests)
│   └── primer_test.py       # Ejemplo original de True Lies
│
├── rag_testing/
│   ├── rag_chatbot.py       # Chatbot con RAG
│   └── rag_tests.py         # Tests de RAG (5 tests)
│
├── README.md                # Este archivo
└── venv/                    # Entorno virtual
```

## 🚀 Inicio Rápido

### Conversation Testing

```bash
cd conversation_testing

# Ver chatbot
python simple_chatbot.py

# Ejecutar tests
python simple_tests.py
```

### RAG Testing

```bash
cd rag_testing

# Ver chatbot con RAG
python rag_chatbot.py

# Ejecutar tests de RAG
python rag_tests.py
```

## 📊 Cómo Funciona

### Conversation Testing

**Chatbot**:

```python
from simple_chatbot import SimpleCustomerBot

bot = SimpleCustomerBot()
response = bot.respond("¿Cuál es el estado de mi orden?")
```

**Tests**:

```python
from true_lies import ConversationValidator

validador = ConversationValidator()
validador.add_turn_and_report(
    user_input="¿Cuál es el estado de mi orden ORD-001?",
    bot_response=bot.respond("¿Cuál es el estado de mi orden ORD-001?"),
    expected_facts={'topic': 'orden', 'order_number': 'ORD-001'},
    title="TEST - Entiende órdenes"
)
```

### RAG Testing

**Chatbot**:

```python
from rag_chatbot import SimpleRAGChatbot

bot = SimpleRAGChatbot()

# Recuperar documento
retrieved = bot.retrieve("¿Política de devoluciones?")
print(retrieved['id'])  # 'policy_001'

# Generar respuesta basada en documento
response = bot.respond("¿Política de devoluciones?")
```

**Tests**:

```python
validador.add_turn_and_report(
    user_input="¿Cuál es la política de devoluciones?",
    bot_response=bot.respond("¿Cuál es la política de devoluciones?"),
    expected_facts={
        'document_id': 'policy_001',
        'topic': 'devoluciones',
        'mentions_days': '30'
    },
    title="TEST - Recupera política de devoluciones"
)
```

## ✅ Tests Incluidos

### Conversation Testing (5 tests)

| Test   | Descripción             |
| ------ | ----------------------- |
| TEST 1 | ¿Responde a saludos?    |
| TEST 2 | ¿Entiende órdenes?      |
| TEST 3 | ¿Entiende devoluciones? |
| TEST 4 | ¿Entiende facturación?  |
| TEST 5 | ¿Se identifica?         |

### RAG Testing (5 tests)

| Test   | Descripción                          |
| ------ | ------------------------------------ |
| TEST 1 | ¿Recupera política de devoluciones?  |
| TEST 2 | ¿Recupera política de envíos?        |
| TEST 3 | ¿Recupera política de facturación?   |
| TEST 4 | ¿Recupera FAQ sobre rastreo?         |
| TEST 5 | ¿Recupera FAQ sobre métodos de pago? |

## 📚 Documentación Adicional

### Análisis de Cobertura RAG

Ver `rag_testing/ANALISIS_COBERTURA_RAG.md` para:

- Aspectos contemplados en el RAG
- Análisis de cobertura (60%)
- Recomendaciones de mejora
- Checklist de mejoras futuras

### Referencia Rápida de Comandos

Ver `COMANDOS.md` para:

- Todos los comandos disponibles
- Flujos completos
- Tips y trucos
- Solución de problemas

---

## 🔧 Personalización

### Agregar un Nuevo Test

```python
# En simple_tests.py
validador.add_turn_and_report(
    user_input="Tu pregunta",
    bot_response=bot.respond("Tu pregunta"),
    expected_facts={'tu_parametro': 'valor'},
    title="TEST X - Tu descripción"
)
```

### Modificar el Chatbot

```python
# En simple_chatbot.py
def respond(self, user_input: str) -> str:
    user_lower = user_input.lower()

    if "palabra_clave" in user_lower:
        return "Tu respuesta"

    return "Respuesta genérica"
```

## 📚 Recursos

- **Ejemplo Original**: Ver `primer_test.py`
- **Documentación True Lies**: https://github.com/true-lies/true-lies-validator

## 🎯 Flujo de Trabajo

```
1. Editar chatbot (simple_chatbot.py)
   ↓
2. Ejecutar: python simple_chatbot.py
   ↓
3. Editar tests (simple_tests.py)
   ↓
4. Ejecutar: python simple_tests.py
   ↓
5. Revisar resultados
```

## ✨ Características

✅ Simple - Solo lo necesario  
✅ Directo - Sigue True Lies  
✅ Flexible - Defines tus tests  
✅ Escalable - Agrega tests fácilmente

---

**Versión**: 1.0  
**Basado en**: True Lies Validator  
**Estado**: ✅ Listo para usar
