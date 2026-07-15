import asyncio
import sys
from aries_cloudagent.commands.start import execute

# 1. Configuración de compatibilidad para Windows
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    
    # Bypass para el error de señales en Windows
    loop.add_signal_handler = lambda *args, **kwargs: None

if __name__ == "__main__":
    # 2. Definimos los argumentos SIN la palabra 'start'
    # La función execute() ya asume que el comando es start.
    aca_params = [
        "--arg-file", "config.yaml"
    ]
    
    print("--- Iniciando Agente de la Universidad ---")
    print("Cargando configuración desde config.yaml...")
    
    try:
        # Invocamos el motor directamente
        execute(aca_params)
    except Exception as e:
        print(f"\nError al arrancar el agente: {e}")