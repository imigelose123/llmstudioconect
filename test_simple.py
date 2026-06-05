"""
Test simple para verificar que LM Studio responde correctamente.
"""

import os
from openai import OpenAI

lm_studio_url = os.environ.get("LM_STUDIO_URL", "http://localhost:1234")

print("Conectando a LM Studio...")
print(f"URL: {lm_studio_url}")
print()

client = OpenAI(
    base_url=f"{lm_studio_url}/v1",
    api_key="not-needed",
)

print("Enviando pregunta simple: '¿Cuál es la capital de Francia?'")
print("-" * 60)

try:
    response = client.chat.completions.create(
        model="local-model",  # LM Studio usa este nombre por defecto
        messages=[
            {"role": "user", "content": "¿Cuál es la capital de Francia? Responde en una frase."}
        ],
        max_tokens=50,
    )

    respuesta = response.choices[0].message.content
    print(f"Respuesta: {respuesta}")
    print()

    if respuesta and len(respuesta.strip()) > 3:
        print("✓ El modelo responde correctamente")
    else:
        print("✗ El modelo no responde bien")

except Exception as e:
    print(f"Error: {e}")
