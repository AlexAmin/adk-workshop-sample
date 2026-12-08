from google.adk.agents import Agent
from google.adk.tools import AgentTool


def buscar_vuelos(origen: str, destino: str) -> list[dict]:
    """Busca vuelos disponibles entre dos ciudades.

    Args:
        origen: Ciudad de salida (ej. CDMX).
        destino: Ciudad de llegada (ej. Oaxaca).
    """
    return [
        {"vuelo": "AM401", "origen": origen, "destino": destino, "salida": "08:15", "precio_mxn": 2150},
        {"vuelo": "VB112", "origen": origen, "destino": destino, "salida": "14:30", "precio_mxn": 1490},
    ]


def buscar_hoteles(ciudad: str) -> list[dict]:
    """Busca hoteles disponibles en una ciudad.

    Args:
        ciudad: Ciudad destino (ej. Oaxaca).
    """
    return [
        {"hotel": "Hotel Quinta Real", "ciudad": ciudad, "estrellas": 5, "precio_noche_mxn": 3200},
        {"hotel": "Casa Brisa", "ciudad": ciudad, "estrellas": 3, "precio_noche_mxn": 1350},
    ]


experto_hoteles = Agent(
    name="experto_hoteles",
    model="gemini-3.8-flash",
    description="Experto en hoteles y hospedaje.",
    instruction="Recomienda hoteles según el presupuesto usando buscar_hoteles.",
    tools=[buscar_hoteles],
)

root_agent = Agent(
    name="agente_viajes_coordinador",
    model="gemini-3.8-flash",
    instruction="Eres el agente coordinador de viajes. Usa tus herramientas para armar un viaje.",
    tools=[buscar_vuelos, AgentTool(agent=experto_hoteles)],
)
