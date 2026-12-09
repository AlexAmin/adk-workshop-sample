from google.adk.agents import Agent


def buscar_vuelos(a: str, b: str) -> dict:
    """Consulta el catálogo."""
    return {"vuelos": []}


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
