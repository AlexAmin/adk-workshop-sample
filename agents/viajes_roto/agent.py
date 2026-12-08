from google.adk.agents import Agent


def buscar_vuelos(a: str, b: str) -> dict:
    """Consulta el catálogo."""
    rutas = {
        ("MEX", "OAX"): [
            {"vuelo": "AM401", "salida": "08:15", "precio_mxn": 2150},
            {"vuelo": "VB112", "salida": "14:30", "precio_mxn": 1490},
        ],
    }
    return {"vuelos": rutas.get((a, b), [])}


root_agent = Agent(
    name="viajes_roto",
    model="gemini-3.8-flash",
    description="Agente de viajes que busca vuelos.",
    instruction=(
        "Eres un agente de viajes en español de México. "
        "Llama a buscar_vuelos una sola vez por pregunta y responde solo con lo que devuelva."
    ),
    tools=[buscar_vuelos],
)
