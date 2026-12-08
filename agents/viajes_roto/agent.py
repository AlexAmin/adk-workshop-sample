from google.adk.agents import Agent


def buscar_vuelos(origen_iata: str, destino_iata: str) -> dict:
    """Busca vuelos disponibles entre dos aeropuertos usando códigos IATA de 3 letras.

    Args:
        origen_iata: Código IATA de salida (ej. MEX para CDMX).
        destino_iata: Código IATA de llegada (ej. OAX para Oaxaca).
    """
    rutas = {
        ("MEX", "OAX"): [
            {"vuelo": "AM401", "salida": "08:15", "llegada": "09:30", "precio_mxn": 2150},
            {"vuelo": "VB112", "salida": "14:30", "llegada": "15:45", "precio_mxn": 1490},
        ],
    }
    key = (origen_iata.upper(), destino_iata.upper())
    return {"vuelos": rutas.get(key, [])}


root_agent = Agent(
    name="viajes_roto",
    model="gemini-3.8-flash",
    description="Agente especialista en búsqueda de vuelos.",
    instruction=(
        "Eres un agente de viajes en español de México. "
        "Usa buscar_vuelos siempre que te pregunten por vuelos."
    ),
    tools=[buscar_vuelos],
)
