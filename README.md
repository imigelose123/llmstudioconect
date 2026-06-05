# LM Studio - Países Más Altos

Programa en Python que se conecta a **LM Studio** con el modelo **Gemma** para consultar los 10 países más altos del mundo.

## Requisitos

- Python 3.8 o superior
- LM Studio ejecutándose
- Modelo Gemma cargado en LM Studio
- Server API activado en LM Studio (botón ❤️ Server)

## Instalación con uv (recomendado)

1. **Instalar uv** (si no lo tienes):
```bash
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

2. **Instalar dependencias y crear entorno virtual**:
```bash
uv sync
```

3. **Ejecutar el programa**:
```bash
uv run paises_altos.py
```

## Configuración en LM Studio

Antes de ejecutar el programa:

1. Abre LM Studio
2. Carga un modelo (Gemma u otro)
3. Activa el **Server API** (botón ❤️ Server en la parte inferior)
4. Verifica que el puerto sea **1234** (es el default)

## Variables de entorno (opcional)

```bash
# URL de LM Studio (default: http://localhost:1234)
$env:LM_STUDIO_URL="http://localhost:1234"

# Modelo a usar (default: gemma)
$env:LM_STUDIO_MODEL="gemma"
```

## Uso

Ejecutar el programa:

```bash
uv run paises_altos.py
```

## Personalización

Puedes modificar el programa para:
- Cambiar el modelo (modifica `LM_STUDIO_MODEL` o el código)
- Ajustar el parámetro `temperature` para respuestas más creativas o más deterministas
- Cambiar el puerto si LM Studio usa uno diferente
- Hacer otras preguntas geográficas o de conocimiento general

## Ejemplo de salida

```
============================================================
Consultando los 10 países más altos del mundo...
============================================================

Aquí están los 10 países con las elevaciones máximas más altas del mundo:

1. Nepal - 8.848 m (Monte Everest)
2. China - 8.848 m (Monte Everest, en la frontera con Nepal)
3. Pakistán - 8.611 m (K2)
4. India - 8.586 m (Kanchenjunga)
5. Bolivia - 6.961 m (Nevado Sajama)
6. Perú - 6.768 m (Huascarán)
7. Argentina - 6.961 m (Aconcagua)
8. Chile - 6.893 m (Ojos del Salado)
9. Estados Unidos - 6.190 m (Denali)
10. Tanzania - 5.895 m (Monte Kilimanjaro)
============================================================
```

## Solución de problemas

Si recibes errores de conexión:

1. **Verifica que LM Studio esté ejecutándose** con el modelo cargado

2. **Activa el Server API** - Busca el botón ❤️ Server en la parte inferior de LM Studio

3. **Verifica el puerto** - Debería ser 1234 por defecto. Si usas otro:
```bash
$env:LM_STUDIO_URL="http://localhost:OTRO_PUERTO"
```

4. **Verifica que el modelo esté cargado** - El modelo debe aparecer en la interfaz de LM Studio
