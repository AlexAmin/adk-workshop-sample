from google.adk.agents import Agent

root_agent = Agent(
    name="hola",
    model="gemini-3.8-flash",
    description="Un agente de viajes.",
    instruction="Eres un agente de viajes amigable. Habla español de México y sé breve.",
)
