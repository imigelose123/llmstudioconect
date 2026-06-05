"""
Programa que se conecta a LM Studio con Gemma para consultar los 10 países más altos del mundo.
"""

import os
import requests


def pregunta_paises_mas_altos():
    """
    Conecta con LM Studio usando el formato correcto de su API.
    """
    # Configuración de LM Studio
    lm_studio_url = os.environ.get("LM_STUDIO_URL", "http://localhost:1234")
    model = os.environ.get("LM_STUDIO_MODEL", "google/gemma-4-e4b")

    print(f"🔷 Conectando a: {lm_studio_url}")
    print(f"🔷 Modelo: {model}")
    print()

    # Headers
    headers = {
        "Content-Type": "application/json",
    }

    # Cuerpo de la petición - formato LM Studio
    payload = {
        "model": model,
        "system_prompt": "Responde de forma concisa.",
        "input": "Los 10 países más altos del mundo con su altitud en metros. Lista numerada."
    }

    print("📤 Petición enviada:")
    print(f"   URL: {lm_studio_url}/api/v1/chat")
    print(f"   Model: {model}")
    print(f"   System Prompt: {payload['system_prompt'][:50]}...")
    print(f"   Input: {payload['input'][:60]}...")
    print()

    # Hacer la petición
    print("⏳ Esperando respuesta del modelo (puede tardar varios minutos)...")
    response = requests.post(f"{lm_studio_url}/api/v1/chat", headers=headers, json=payload, timeout=300)
    print(f"✅ Status Code: {response.status_code}")
    print()

    if response.status_code != 200:
        print(f"❌ Error en la petición:")
        print(f"   {response.text}")
        return None

    # Obtener la respuesta
    data = response.json()

    print("📥 Respuesta cruda (keys):")
    print(f"   {list(data.keys())}")
    print()

    # La respuesta de LM Studio viene en el campo 'output' o 'content'
    if "output" in data:
        respuesta = data["output"]
    elif "content" in data:
        respuesta = data["content"]
    elif "choices" in data and len(data["choices"]) > 0:
        respuesta = data["choices"][0].get("message", {}).get("content", "")
    else:
        print("❌ No se encontró campo de respuesta")
        print(f"   Respuesta completa: {data}")
        return None

    print("📝 Respuesta del modelo (raw):")
    print("─" * 60)
    print(repr(respuesta))
    print("─" * 60)
    print()

    return respuesta


def main():
    print("=" * 60)
    print("Consultando los 10 países más altos del mundo...")
    print("=" * 60)
    print()

    try:
        resultado = pregunta_paises_mas_altos()
        if resultado:
            print("🌍 RESULTADO:")
            print("=" * 60)
            print(resultado)
            print("=" * 60)

    except Exception as e:
        print(f"❌ Error al conectar con LM Studio: {e}")
        import traceback
        traceback.print_exc()
        print("\nAsegúrate de que LM Studio esté ejecutándose con:")
        print("  - Server API activado")
        print("  - Modelo cargado")
        print("  - Puerto correcto")


if __name__ == "__main__":
    main()
