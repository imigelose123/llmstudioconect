"""
Test de diagnóstico completo para LM Studio.
"""

import os
import requests
from openai import OpenAI

lm_studio_url = os.environ.get("LM_STUDIO_URL", "http://localhost:1234")

print("=" * 60)
print("DIAGNÓSTICO LM STUDIO")
print("=" * 60)
print()

# 1. Verificar disponibilidad del modelo
print("1. Verificando modelos disponibles...")
try:
    response = requests.get(f"{lm_studio_url}/v1/models", timeout=5)
    if response.status_code == 200:
        models = response.json()
        print(f"   Modelos: {models}")
    else:
        print(f"   Status: {response.status_code}")
except Exception as e:
    print(f"   Error: {e}")

print()

# 2. Test con requests directo
print("2. Test directo con requests...")
payload = {
    "model": "local-model",
    "messages": [{"role": "user", "content": "Hola"}],
    "max_tokens": 50,
}

try:
    response = requests.post(f"{lm_studio_url}/v1/chat/completions", json=payload, timeout=30)
    print(f"   Status: {response.status_code}")

    if response.status_code == 200:
        data = response.json()
        print(f"   Keys: {list(data.keys())}")

        if "choices" in data:
            print(f"   Choices: {len(data['choices'])}")
            if len(data['choices']) > 0:
                content = data['choices'][0].get('message', {}).get('content', '')
                print(f"   Respuesta: '{content}'")
        else:
            print(f"   Response: {data}")
    else:
        print(f"   Error: {response.text[:300]}")
except Exception as e:
    print(f"   Error: {type(e).__name__}: {e}")

print()

# 3. Test con OpenAI client
print("3. Test con OpenAI client...")
try:
    client = OpenAI(
        base_url=f"{lm_studio_url}/v1",
        api_key="not-needed",
    )

    response = client.chat.completions.create(
        model="local-model",
        messages=[{"role": "user", "content": "Hola, ¿cómo estás?"}],
        max_tokens=50,
    )

    respuesta = response.choices[0].message.content
    print(f"   Respuesta: '{respuesta}'")

    if respuesta and len(respuesta.strip()) > 0:
        print("   ✓ OpenAI client funciona")
    else:
        print("   ✗ Respuesta vacía")

except Exception as e:
    print(f"   Error: {type(e).__name__}: {e}")

print()
print("=" * 60)
