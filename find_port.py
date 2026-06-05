"""
Script para buscar en qué puerto está LM Studio.
"""

import socket
import requests

print("Buscando LM Studio en puertos comunes...")
print()

# Puertos comunes para LM Studio
puertos_comunes = [1234, 8000, 8001, 5000, 3000, 8080, 8888, 11434]
puertos_encontrados = []

for puerto in puertos_comunes:
    try:
        # Intentar conectar
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        resultado = sock.connect_ex(('localhost', puerto))
        sock.close()

        if resultado == 0:
            print(f"✓ Puerto {puerto} está en uso - Verificando si es LM Studio...")
            try:
                response = requests.get(f"http://localhost:{puerto}/", timeout=2)
                if "lm-studio" in response.text.lower() or response.status_code == 200:
                    print(f"  → Probablemente es LM Studio")
                    puertos_encontrados.append(puerto)
                else:
                    print(f"  → Probablemente NO es LM Studio (status: {response.status_code})")
            except:
                print(f"  → No responde a HTTP")
    except:
        pass

print()
print("=" * 60)

if puertos_encontrados:
    print(f"LM Studio encontrado en el puerto: {puertos_encontrados[0]}")
    print()
    print("Usa este comando:")
    print(f'$env:LM_STUDIO_URL="http://localhost:{puertos_encontrados[0]}"')
    print("uv run paises_altos.py")
else:
    print("No se encontró LM Studio en puertos comunes.")
    print()
    print("Soluciones:")
    print("1. Activa el Server API en LM Studio (botón ❤️ Server)")
    print("2. O dime el puerto exacto que muestra LM Studio")
