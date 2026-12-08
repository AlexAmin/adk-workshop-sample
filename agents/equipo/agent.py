from google.adk import Agent, Workflow
from google.adk.workflow import JoinNode, START

MODEL = "gemini-3.8-flash"


def buscar_vuelos(origen: str, destino: str) -> list[dict]:
    """Busca vuelos disponibles entre dos ciudades."""
    return [
        {"vuelo": "AM401", "origen": origen, "destino": destino, "salida": "08:15", "precio_mxn": 2150},
        {"vuelo": "VB112", "origen": origen, "destino": destino, "salida": "14:30", "precio_mxn": 1490},
    ]


def buscar_hoteles(ciudad: str) -> list[dict]:
    """Busca hoteles disponibles en una ciudad."""
    return [
        {"hotel": "Hotel Quinta Real", "ciudad": ciudad, "estrellas": 5, "precio_noche_mxn": 3200},
        {"hotel": "Casa Brisa", "ciudad": ciudad, "estrellas": 3, "precio_noche_mxn": 1350},
    ]


vuelos = Agent(
    name="experto_vuelos",
    model=MODEL,
    instruction="Eres experto en vuelos. Propón la mejor opción con buscar_vuelos.",
    tools=[buscar_vuelos],
)

hoteles = Agent(
    name="experto_hoteles",
    model=MODEL,
    instruction="Eres experto en hoteles. Propón la mejor opción con buscar_hoteles.",
    tools=[buscar_hoteles],
)

chat = Agent(
    name="agente_viajes",
    model=MODEL,
    instruction=(
        "Eres el agente de viajes. Con las propuestas del experto en vuelos y del "
        "experto en hoteles, arma un itinerario coherente en español de México."
    ),
)

# Los dos expertos corren en paralelo; JoinNode espera a ambos y chat arma el itinerario.
root_agent = Workflow(
    name="viajes_equipo",
    edges=[(START, (vuelos, hoteles), JoinNode(name="unir"), chat)],
)
