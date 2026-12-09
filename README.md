# Taller ADK · DevFest CDMX 2026

Código de ejemplo para el reto de depuración del taller: un agente de viajes que **no funciona** como debería. Tu misión es descubrir por qué usando `adk web`.

## 1. Prepara tu entorno

Necesitas Python 3.11+, [uv](https://docs.astral.sh/uv/) y un proyecto de Google Cloud con tus créditos del taller y la API de Vertex AI (GEAP) habilitada. Si no tienes nada instalado, usa [Cloud Shell](https://shell.cloud.google.com).

```bash
git clone https://github.com/AlexAmin/adk-workshop-sample.git
cd adk-workshop-sample
cp .env.example .env    # pon tu GOOGLE_CLOUD_PROJECT
uv sync
gcloud auth application-default login   # no hace falta en Cloud Shell
```

Los créditos del taller solo funcionan con Gemini Enterprise Agent Platform (GEAP). Deja `GOOGLE_GENAI_USE_ENTERPRISE=true` en tu `.env` y no uses una API key de Gemini.

## 2. Abre la UI de desarrollo

```bash
uv run adk web --reload_agents agents
```

Abre la URL que aparece (normalmente http://localhost:8000). En el selector de arriba a la izquierda hay dos agentes:

| Agente | Para qué |
| --- | --- |
| `hola` | Comprueba tu setup. Si te saluda, todo está bien. |
| `viajes_roto` | El reto. |

## 3. El reto

Elige `viajes_roto` y pregúntale:

> ¿Qué vuelos hay de CDMX a Oaxaca?

Debería encontrar dos vuelos de CDMX a Oaxaca (AM401 y VB112), pero el agente dice que no hay. ¿Por qué?

No adivines leyendo el código primero. Usa `adk web` para ver qué pasó:

- **Events**: cada paso del turno. Haz clic en la llamada a `buscar_vuelos`. ¿Con qué argumentos la llamó el modelo, y qué le devolvió la tool?
- **Request**: lo que ADK le mandó al modelo. ¿Qué sabe el modelo sobre `buscar_vuelos` y sus parámetros?
- **Trace**: cuánto tardó cada paso.

Cuando encuentres el problema, arréglalo en `agents/viajes_roto/agent.py`. Con `--reload_agents`, `adk web` carga tu cambio al guardar; empieza una sesión nueva (**+ New Session**) y vuelve a preguntar. Si lo arrancaste sin esa opción, detenlo con Ctrl+C y vuelve a correrlo.

<details>
<summary>Pista 1</summary>

En **Events**, el modelo sí llamó a `buscar_vuelos` con CDMX y Oaxaca. Mira la respuesta de la tool: ¿qué trae `vuelos`?

</details>

<details>
<summary>Pista 2</summary>

El modelo no inventó nada: respondió con lo que le dio tu código. Abre `buscar_vuelos`: ¿qué regresa?

</details>

<details>
<summary>Pista 3</summary>

Ya que regrese los vuelos, ponle nombres claros: el modelo solo conoce tu función por su nombre, sus parámetros y su docstring. ¿Qué le dicen `a`, `b` y "Consulta el catálogo"?

</details>

## 4. La solución y más

La rama [`solucion`](https://github.com/AlexAmin/adk-workshop-sample/tree/solucion) tiene el agente arreglado y los ejemplos que no caben en una hora:

- `skills`: un agente con una skill (`SKILL.md`)
- `agent_tool`: un coordinador que usa a otro agente como herramienta
- `equipo`: un equipo multi-agente en paralelo
- `tests/`: una evaluación con `adk eval`

## Enlaces

- Documentación de ADK: [adk.dev](https://adk.dev)
- ADK para Python: [github.com/google/adk-python](https://github.com/google/adk-python)

## Correr la evaluación (rama `solucion`)

```bash
uv sync --extra eval
uv run adk eval agents/viajes_roto tests/viaje.evalset.json --config_file_path=tests/test_config.json --print_detailed_results
```
