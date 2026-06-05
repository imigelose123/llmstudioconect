"""
Script de diagnóstico para verificar la conexión con LM Studio.
"""

import requests
import json

# Puerto y URL
base_url = "http://localhost:1234"

print("=" * 60)
print("Diagnóstico de conexión con LM Studio")
print("=" * 60)
print()

# Probar diferentes endpoints
endpoints = [
    "/",
    "/v1",
    "/v1/models",
    "/v1/chat/completions",
    "/health",
]

print("1. Probando conexión básica...")
try:
    response = requests.get(base_url, timeout=5)
    print(f"   ✓ Conexión exitosa - Status: {response.status_code}")
except Exception as e:
    print(f"   ✗ Error de conexión: {e}")
    print("\n   Verifica que:")
    print("   - LM Studio esté abierto")
    print("   - El Server API esté activado (❤️ Server)")
    exit(1)

print()
print("2. Probando endpoints disponibles...")

for endpoint in endpoints:
    try:
        url = f"{base_url}{endpoint}"
        response = requests.get(url, timeout=5)
        if response.status_code < 400:
            print(f"   ✓ {endpoint} - Status: {response.status_code}")
            if endpoint == "/v1/models":
                try:
                    data = response.json()
                    print(f"      Modelos: {json.dumps(data, indent=6)}")
                except:
                    pass
    except Exception as e:
        print(f"   ✗ {endpoint} - Error: {type(e).__name__}")

print()
print("3. Verificando endpoint de chat completions...")

# Probar petición simple
test_payload = {
    "model": "gemma",
    "messages": [{"role": "user", "content": "Hola"}],
    "max_tokens": 10,
}

for endpoint in ["/v1/chat/completions", "/chat/completions"]:
    try:
        url = f"{base_url}{endpoint}"
        print(f"   Probando {url}...")
        response = requests.post(url, json=test_payload, timeout=10)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print(f"   ✓ Endpoint encontrado: {endpoint}")
            data = response.json()
            if "choices" in data and len(data["choices"]) > 0:
                print(f"   Respuesta: {data['choices'][0].get('message', {}).get('content', 'N/A')}")
        else:
            print(f"   Response: {response.text[:200]}")
    except Exception as e:
        print(f"   ✗ Error: {type(e).__name__}: {e}")

print()
print("=" * 60)
