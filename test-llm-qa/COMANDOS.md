# 📋 Referencia Rápida de Comandos

Guía rápida de comandos para usar el framework de testing.

---

## 🚀 Inicio Rápido

### Activar Entorno Virtual

```bash
# Windows (PowerShell)
venv\Scripts\Activate.ps1

# Windows (CMD)
venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate
```

### Desactivar Entorno Virtual

```bash
deactivate
```

---

## 🧪 Conversation Testing

### Ubicación

```bash
cd test-llm-qa/conversation_testing
```

### Ver Chatbot

```bash
python simple_chatbot.py
```

**Resultado**: Muestra ejemplos de conversación

### Ejecutar Tests

```bash
python simple_tests.py
```

**Resultado**: Ejecuta 5 tests de conversación

### Ver Ejemplo Original

```bash
python primer_test.py
```

**Resultado**: Ejemplo básico de True Lies

---

## 🔍 RAG Testing

### Ubicación

```bash
cd test-llm-qa/rag_testing
```

### Ver Chatbot con RAG

```bash
python rag_chatbot.py
```

**Resultado**: Muestra ejemplos de recuperación de documentos

### Ejecutar Tests de RAG

```bash
python rag_tests.py
```

**Resultado**: Ejecuta 5 tests de RAG

---

## 📊 Flujo Completo

### 1. Desde la Raíz

```bash
# Ir a la carpeta del proyecto
cd test-llm-qa

# Conversation Testing
cd conversation_testing
python simple_chatbot.py
python simple_tests.py

# Volver a la raíz
cd ..

# RAG Testing
cd rag_testing
python rag_chatbot.py
python rag_tests.py
```

### 2. Desde Cualquier Ubicación

```bash
# Conversation Testing
python test-llm-qa/conversation_testing/simple_chatbot.py
python test-llm-qa/conversation_testing/simple_tests.py

# RAG Testing
python test-llm-qa/rag_testing/rag_chatbot.py
python test-llm-qa/rag_testing/rag_tests.py
```

---

## 🛠️ Gestión de Dependencias

### Instalar Dependencias

```bash
pip install -r requirements.txt
```

### Ver Dependencias Instaladas

```bash
pip list
```

### Actualizar Dependencias

```bash
pip install --upgrade -r requirements.txt
```

---

## 📁 Estructura de Carpetas

### Ver Estructura

```bash
# Windows
tree test-llm-qa

# Linux/Mac
tree test-llm-qa
```

### Listar Archivos

```bash
# Windows
dir test-llm-qa

# Linux/Mac
ls -la test-llm-qa
```

---

## 🔧 Editar Archivos

### Conversation Testing

```bash
# Editar chatbot
code test-llm-qa/conversation_testing/simple_chatbot.py

# Editar tests
code test-llm-qa/conversation_testing/simple_tests.py
```

### RAG Testing

```bash
# Editar chatbot
code test-llm-qa/rag_testing/rag_chatbot.py

# Editar tests
code test-llm-qa/rag_testing/rag_tests.py
```

---

## 📖 Documentación

### Ver README Principal

```bash
cat test-llm-qa/README.md
```

### Ver README Simplificado

```bash
cat test-llm-qa/README_SIMPLE.md
```

### Ver Este Archivo

```bash
cat test-llm-qa/COMANDOS.md
```

---

## 🐛 Debugging

### Ejecutar con Salida Detallada

```bash
# Conversation Testing
python -u test-llm-qa/conversation_testing/simple_tests.py

# RAG Testing
python -u test-llm-qa/rag_testing/rag_tests.py
```

### Ver Errores

```bash
# Redirigir errores a archivo
python simple_tests.py 2> errores.txt

# Ver archivo de errores
cat errores.txt
```

---

## 🧹 Limpieza

### Eliminar Caché de Python

```bash
# Windows
rmdir /s __pycache__

# Linux/Mac
rm -rf __pycache__
```

### Eliminar Archivos .pyc

```bash
# Windows
del *.pyc

# Linux/Mac
find . -name "*.pyc" -delete
```

---

## 📝 Resumen Rápido

| Tarea                | Comando                                               |
| -------------------- | ----------------------------------------------------- |
| Activar venv         | `venv\Scripts\Activate.ps1`                           |
| Ver Conversation Bot | `cd conversation_testing && python simple_chatbot.py` |
| Tests Conversation   | `cd conversation_testing && python simple_tests.py`   |
| Ver RAG Bot          | `cd rag_testing && python rag_chatbot.py`             |
| Tests RAG            | `cd rag_testing && python rag_tests.py`               |
| Desactivar venv      | `deactivate`                                          |

---

## 💡 Tips

### Ejecutar Múltiples Comandos

```bash
# Windows (PowerShell)
cd conversation_testing; python simple_chatbot.py; python simple_tests.py

# Linux/Mac
cd conversation_testing && python simple_chatbot.py && python simple_tests.py
```

### Crear Alias

```bash
# Windows (PowerShell)
Set-Alias -Name test-conv -Value "cd conversation_testing; python simple_tests.py"

# Linux/Mac
alias test-conv="cd conversation_testing && python simple_tests.py"
```

### Ejecutar en Background

```bash
# Windows
Start-Process python -ArgumentList "simple_tests.py"

# Linux/Mac
python simple_tests.py &
```

---

## 🆘 Problemas Comunes

### "No such file or directory"

**Solución**: Asegúrate de estar en la carpeta correcta

```bash
cd test-llm-qa
```

### "Module not found"

**Solución**: Activa el entorno virtual

```bash
venv\Scripts\Activate.ps1
```

### "Permission denied"

**Solución**: En Linux/Mac, usa `chmod`

```bash
chmod +x simple_tests.py
```

---

**Última actualización**: Noviembre 2025  
**Versión**: 1.0
