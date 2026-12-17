import os
import requests

def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):
    """Consulta a la API de Gemini usando la clave con el parámetro key=API_KEY."""
    clave_api = os.environ.get("GEMINI_API_KEY")

    if not clave_api:
        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."

    prompt = (
        f"Actúa como un ingeniero agrónomo especialista en exportación de arándanos en Lambayeque, Perú. "
        f"Una cámara frigorífica reporta: Lote={lote}, Temperatura={temperatura}°C, "
        f"Humedad={humedad}%, Estado={estado_alerta}. "
        f"Reglas estrictas de planta (NO las cuestiones ni las contradigas): "
        f"menor a 4.0°C es ALERTA: RIESGO DE CONGELAMIENTO; "
        f"entre 4.0°C y 6.0°C es ÓPTIMO; "
        f"mayor a 6.0°C es ALERTA: RIESGO DE DESCOMPOSICIÓN. "
        f"Aceptando el estado reportado como válido, redacta en máximo 2 oraciones cortas "
        f"una recomendación técnica inmediata para el operario."
    )

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={clave_api}"
    payload = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }

    try:
        resp = requests.post(url, json=payload, timeout=20)
        data = resp.json()

        if resp.status_code != 200:
            return f"Error de la API ({resp.status_code}): {data.get('error', {}).get('message', resp.text)}"

        return data["candidates"][0]["content"]["parts"][0]["text"].strip()

    except Exception as error:
        return f"No se pudo conectar con el servicio de IA: {str(error)}"