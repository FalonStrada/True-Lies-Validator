"""
SCRIPT DE VERIFICACIÓN DE SETUP
================================
Verifica que todo esté correctamente configurado antes de empezar

Ejecutar: python verificar_setup.py
"""

import sys
import os

def verificar_python():
    """Verifica versión de Python"""
    print("🐍 Verificando Python...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor} (requiere 3.8+)")
        return False


def verificar_venv():
    """Verifica que esté en un entorno virtual"""
    print("\n📦 Verificando entorno virtual...")
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("   ✅ Entorno virtual activado")
        return True
    else:
        print("   ⚠️  No estás en un entorno virtual")
        print("   💡 Recomendado activar con: source venv/bin/activate")
        return False


def verificar_true_lies():
    """Verifica instalación de True Lies"""
    print("\n🔍 Verificando True Lies Validator...")
    try:
        from true_lies import ConversationValidator
        print("   ✅ True Lies instalado correctamente")
        return True
    except ImportError:
        print("   ❌ True Lies NO instalado")
        print("   💡 Instalar con: pip install true-lies-validator")
        return False


def verificar_dotenv():
    """Verifica python-dotenv"""
    print("\n📄 Verificando python-dotenv...")
    try:
        import dotenv
        print("   ✅ python-dotenv instalado")
        return True
    except ImportError:
        print("   ❌ python-dotenv NO instalado")
        print("   💡 Instalar con: pip install python-dotenv")
        return False


def verificar_env_file():
    """Verifica existencia del archivo .env"""
    print("\n🔐 Verificando archivo .env...")
    if os.path.exists('.env'):
        print("   ✅ Archivo .env existe")
        
        # Leer contenido
        with open('.env', 'r') as f:
            contenido = f.read()
        
        if 'OPENAI_API_KEY' in contenido:
            print("   ✅ Variable OPENAI_API_KEY definida")
            
            # Verificar si tiene una key real (empieza con sk-)
            from dotenv import load_dotenv
            load_dotenv()
            key = os.getenv('OPENAI_API_KEY', '')
            
            if key.startswith('sk-'):
                print("   ✅ API Key configurada (formato válido)")
            else:
                print("   ⚠️  API Key de placeholder (aún no configurada)")
                print("   💡 Obtener en: https://platform.openai.com/api-keys")
        else:
            print("   ⚠️  OPENAI_API_KEY no encontrada en .env")
        
        return True
    else:
        print("   ❌ Archivo .env NO existe")
        print("   💡 Crear con: touch .env (Linux/Mac) o type nul > .env (Windows)")
        return False


def verificar_openai():
    """Verifica instalación de openai (opcional)"""
    print("\n🤖 Verificando OpenAI SDK (opcional)...")
    try:
        import openai
        print("   ✅ OpenAI SDK instalado")
        return True
    except ImportError:
        print("   ⚠️  OpenAI SDK NO instalado (opcional para tests con API)")
        print("   💡 Instalar con: pip install openai")
        return False


def verificar_estructura():
    """Verifica estructura de carpetas"""
    print("\n📁 Verificando estructura de proyecto...")
    archivos_necesarios = ['.env', 'requirements.txt']
    todos_ok = True
    
    for archivo in archivos_necesarios:
        if os.path.exists(archivo):
            print(f"   ✅ {archivo}")
        else:
            print(f"   ⚠️  {archivo} no encontrado")
            todos_ok = False
    
    return todos_ok


def main():
    """Ejecutar todas las verificaciones"""
    print("="*60)
    print("🔧 VERIFICACIÓN DE SETUP - Test LLM QA")
    print("="*60)
    
    resultados = []
    
    # Ejecutar verificaciones
    resultados.append(("Python 3.8+", verificar_python()))
    resultados.append(("Entorno virtual", verificar_venv()))
    resultados.append(("True Lies Validator", verificar_true_lies()))
    resultados.append(("python-dotenv", verificar_dotenv()))
    resultados.append(("Archivo .env", verificar_env_file()))
    resultados.append(("OpenAI SDK", verificar_openai()))
    resultados.append(("Estructura proyecto", verificar_estructura()))
    
    # Resumen
    print("\n" + "="*60)
    print("📊 RESUMEN")
    print("="*60)
    
    total = len(resultados)
    exitosos = sum(1 for _, ok in resultados if ok)
    
    for nombre, ok in resultados:
        emoji = "✅" if ok else "❌"
        print(f"{emoji} {nombre}")
    
    print("="*60)
    print(f"Total: {exitosos}/{total} verificaciones exitosas")
    
    if exitosos == total:
        print("\n🎉 ¡TODO LISTO! Puedes empezar a crear tests")
        print("📝 Próximo paso: python primer_test.py")
    elif exitosos >= total - 2:
        print("\n⚠️  Casi listo. Revisa los ítems marcados con ❌")
        print("💡 Los items opcionales (⚠️) no son críticos para empezar")
    else:
        print("\n❌ Hay varios problemas. Revisa los pasos de instalación")
    
    print("="*60)


if __name__ == "__main__":
    main()