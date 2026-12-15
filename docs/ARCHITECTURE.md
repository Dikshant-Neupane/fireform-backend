# FireForm Architecture

FireForm fills PDF forms from one incident description. An LLM reads the description and returns the value for each form field; the backend writes those values into the PDF.

This page describes the backend in this repository. The desktop UI is a React app packaged with Electron, in the separate [fireform-frontend](https://github.com/fireform-core/fireform-frontend) repository. It talks to this API at `http://127.0.0.1:8000`.

## How a form gets filled

1.  **Template preparation:** a fillable PDF is uploaded as a template. For a flat PDF, `POST /api/v1/templates/make-fillable` uses `commonforms` to detect form regions and suggest fields.
2.  **Input:** the user types a description, or records audio that is transcribed by Whisper (`faster-whisper` inside the desktop binary, a Whisper container in Docker).
3.  **Schema:** `app/services/form_filler/template.py` reads the PDF's widgets with `pypdf` and builds a JSON schema for the form. Each field is described by the tooltip the form author gave it; tables are detected from the printed grid (`geometry.py`).
4.  **Extraction (single pass):** `app/services/form_filler/filler.py` sends one prompt (instructions, the description, and the schema) to the selected LLM provider. With Ollama the schema is passed as `format`, so the output is constrained to it (`app/services/llm/ollama.py`).
5.  **Filling:** the JSON answer is mapped back to widget names (table rows included) and written into a new PDF.

```mermaid
sequenceDiagram
    participant U as Frontend
    participant R as API route (forms.py / jobs.py)
    participant S as FormService
    participant F as form_filler
    participant L as LLM registry
    participant P as Provider (Ollama by default)

    U->>R: POST /api/v1/forms/fill (template, description)
    R->>S: fill_form(...)
    S->>F: fill(pdf_path, narrative, ...)
    F->>F: create_template(pdf) -> JSON schema
    F->>L: generate_json(prompt, schema, provider, model)
    L->>P: one request, schema-constrained
    P-->>L: JSON answer
    L-->>F: JSON text
    F->>F: expand_output() -> widget values, write PDF
    F-->>S: values + output path
    S-->>R: submission record
    R-->>U: filled PDF path
```

Long fills can also run as background jobs (`POST /api/v1/forms/jobs`, Celery; in the desktop build Celery runs in-process).

## LLM providers

`app/services/llm/` holds one registry of enabled providers. Ollama is the default and runs locally. Custom OpenAI-compatible servers are supported. Hosted providers (Gemini, OpenAI, Anthropic) are optional and stay off until the user enables them (`LLM_ALLOW_EXTERNAL=true`, or the consent setting in the desktop app). See [Multi-LLM support](multi-llm-support/README.md).

## Other services

- **Weather** (`app/services/external_apis/weather_api.py`): calls Open-Meteo when the user asks for it.
- **Address lookup** (`app/services/external_apis/zipcode_api.py`): calls OpenStreetMap Nominatim when the user asks for it.
- **Reports** (`app/services/reporting.py`): report PDFs for a chosen period, built from stored submissions (background job).

## Layers

Routes handle HTTP only, services hold the logic, and all database access goes through `app/db/repositories.py`. See [Project Structure](2.%20PROJECT_STRUCTURE.md).

## Storage

SQLModel tables in `app/models/models.py`, migrated with Alembic (`alembic/versions/`). The desktop build uses SQLite; Docker uses PostgreSQL. See [DATABASE](DATABASE.md).
