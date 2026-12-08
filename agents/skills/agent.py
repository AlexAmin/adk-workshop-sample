from pathlib import Path

from google.adk.agents import Agent
from google.adk.skills import load_skill_from_dir
from google.adk.tools.skill_toolset import SkillToolset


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


skill = load_skill_from_dir(Path(__file__).parent / "skills" / "itinerario")

root_agent = Agent(
    name="agente_skills",
    model="gemini-3.8-flash",
    description="Agente de viajes con Agent Skills bajo demanda.",
    instruction="Eres un agente de viajes. Responde en español de México.",
    tools=[buscar_vuelos, SkillToolset(skills=[skill])],
)
