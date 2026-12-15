# FireForm

[![Digital Public Good](https://img.shields.io/badge/Digital_Public_Good-DPGA-blue.svg)](https://fireform-core.github.io/fireform-website/dpg.html)
[![Research Paper](https://img.shields.io/badge/Research_Paper-Read_PDF-red.svg)](docs/papers/Benchmarking_Local_LLM_Extraction_Pipelines_for_Automated_Emergency_Form_Filling.pdf)

FireForm is an open-source, local-first tool that turns one incident description into filled PDF forms: report once, file everywhere. This repository is the backend (Python / FastAPI). The desktop app lives in [fireform-frontend](https://github.com/fireform-core/fireform-frontend).

FireForm is a recognized Digital Public Good (Digital Public Goods Alliance). It started at Reboot the Earth, a hackathon hosted by the United Nations and UC Santa Cruz, where the original team won 1st place.

Website: [fireform-core.github.io/fireform-website](https://fireform-core.github.io/fireform-website/)

## The problem

First responders often have to report a single incident to several agencies (county sheriff, local police, emergency medical services). Each agency has its own forms, so the same information is typed again and again at the end of a shift.

## How FireForm works

- **One input:** the responder types or dictates one description of the incident. Dictation is transcribed on the user's computer.
- **Extraction:** an LLM (by default a local model through Ollama) reads the description and returns the values for each form's fields as JSON.
- **Filling:** FireForm writes those values into every selected fillable PDF template. Fields with no answer in the description stay empty, and the user reviews the result before using it.

### Features
- **Desktop app** for macOS, Windows and Linux. Installers are on the [fireform-frontend releases](https://github.com/fireform-core/fireform-frontend/releases) page.
- **Works with existing forms:** add any fillable PDF. For flat PDFs, FireForm can suggest form fields to make a fillable template.
- **Local AI by default:** Ollama with open-weight models (default `qwen2.5:3b` in the desktop app). Cloud providers (Gemini, OpenAI, Anthropic) are optional and off until you enable them.
- **Open source:** MIT licensed, built on open-source tools.

## Research

> **[Benchmarking Local LLM Extraction Pipelines for Automated Emergency Form Filling: From Monolithic Schemas to Single-Pass Guided Generation](docs/papers/Benchmarking_Local_LLM_Extraction_Pipelines_for_Automated_Emergency_Form_Filling.pdf)**
> *Marc Vergés Santiago (University of Barcelona), Vincent Harkins (UC Santa Cruz), Abhishek Kumar, Chetan R*

The paper compares five extraction pipeline designs on 56 benchmark cases built from Incident Command System (ICS) incidents. The single-pass, schema-guided pipeline FireForm uses scored 80.0% field accuracy under strict automated matching and 99.5% when list fields are scored without regard to order, which matched the authors' manual review. With `qwen2.5:3b` it scored 81.6% at 15.4 s per form on a single NVIDIA RTX 4090. See Tables 1 and 2 of the paper.

## Code of Conduct

See our [Code of Conduct](CODE_OF_CONDUCT.md).

## Contributing

Contributions are welcome. See the [Contributing Guide](CONTRIBUTING.md), and join us on [Discord](https://discord.gg/GjTvNXTrzP).

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Desktop app

FireForm is available as a desktop application for **macOS**, **Windows** and **Linux**.

### Download

Get the latest installer from the [fireform-frontend releases](https://github.com/fireform-core/fireform-frontend/releases) page:
- **macOS:** `.dmg`
- **Windows:** `.exe` (NSIS installer)
- **Linux:** `.AppImage`

On first run the app needs an internet connection to install Ollama (if it is not already installed) and download the AI model.

### Run from source

```bash
# Backend (this repo): API on http://localhost:8000
make init
make fireform          # Ollama in Docker, pulls the model
make fireform-native   # or: use an Ollama on the host or a remote server (OLLAMA_HOST in docker/.env.dev)

# Frontend (separate repo)
git clone https://github.com/fireform-core/fireform-frontend.git
cd fireform-frontend
npm install
npm run dev
```

> **Note:** The desktop app lives in the [fireform-frontend](https://github.com/fireform-core/fireform-frontend) repository. The backend still needs to be running; see the [Setup Guide](docs/1.%20SETUP.md).

## Acknowledgements

FireForm was first built in 48 hours at the Reboot the Earth 2025 hackathon, hosted by the United Nations and UC Santa Cruz. Thank you to both for hosting the event.

## Citation

If you use FireForm or our benchmark methodology in your research, please cite both the paper and this repository.

### Research paper
```bibtex
@article{verges2026benchmarking,
  title={Benchmarking Local LLM Extraction Pipelines for Automated Emergency Form Filling: From Monolithic Schemas to Single-Pass Guided Generation},
  author={Verg{\'e}s Santiago, Marc and Harkins, Vincent and Kumar, Abhishek and R, Chetan},
  year={2026},
  url={docs/papers/Benchmarking_Local_LLM_Extraction_Pipelines_for_Automated_Emergency_Form_Filling.pdf}
}
```

### Software repository
[![Cite this repository](https://img.shields.io/badge/Cite-FireForm-blue.svg)](CITATION.cff)

You can also use the "Cite this repository" button in the GitHub sidebar to export the citation in your preferred format.

## Ownership and accountability

FireForm is an Open Software Digital Public Good. Ownership of the code and its assets lies with the original creators. This is documented in the [LICENSE](LICENSE) file, on the [project website](https://fireform-core.github.io/fireform-website/dpg.html), and below.

__Contributors (accountable entity):__
- Juan Álvarez Sánchez (@juanalvv)
- Manuel Carriedo Garrido
- Vincent Harkins (@vharkins1)
- Marc Vergés (@marcvergees)
- Jan Sans

## Platform independence

FireForm is built on open-source technologies and has **no mandatory proprietary dependencies**.
- **Frontend:** React, packaged with Electron (Node.js). Dependencies are listed in `package.json` in the [fireform-frontend](https://github.com/fireform-core/fireform-frontend) repository.
- **Backend:** Python and FastAPI, with SQLite (desktop app) or PostgreSQL (Docker). Dependencies are listed in `requirements.txt`.
- **AI system:** [Ollama](https://ollama.com/) running open-weight LLMs (default Qwen 2.5), or an OpenAI-compatible server you run yourself. Cloud providers (Gemini, OpenAI, Anthropic) are optional. See [Multi-LLM support](docs/multi-llm-support/README.md).
- **Voice transcription:** Whisper models running on your machine (faster-whisper inside the desktop app, a Whisper container in Docker).

All dependencies can be checked in the [GitHub dependency graph (SBOM)](https://github.com/fireform-core/fireform-backend/network/dependencies).

## Data formats

- **Extracted data:** the values the model extracts are returned as **JSON**.
- **Filled forms:** standard **PDF** files.
- **Storage:** templates, submissions and settings are stored in **SQLite** (desktop app) or **PostgreSQL** (Docker), both open-source databases.
- **Access:** stored data can be read or exported through the local FastAPI endpoints.

## Privacy and applicable laws

FireForm is **local by default**: extraction (Ollama) and transcription (Whisper) run on the user's computer. Data leaves the computer only in these cases:

- **Cloud AI providers (optional):** if you enable Gemini, OpenAI or Anthropic and choose that provider, the incident text and form fields are sent to it. Hosted providers stay off until enabled (`LLM_ALLOW_EXTERNAL=true` in Docker, or the consent setting in the desktop app).
- **Weather and address lookups (optional):** when used, the location you entered is sent to Open-Meteo (weather) or OpenStreetMap Nominatim (address).
- **First-run downloads:** the desktop app downloads Ollama (if missing) and the AI model; the Docker stack pulls the model.

Operators should also know:

- **PII is stored locally.** Incident descriptions, names, dates and other personal information are written into filled PDF files and stored in the local database (`FormSubmission` records). They stay on disk until deleted.
- **Operator responsibility.** The security of that data depends on the host system, filesystem permissions, backups and access controls.

FireForm is not certified under any privacy or health-data law. For data handling details, see the [Privacy Policy](https://fireform-core.github.io/fireform-website/privacy.html).

## Data deletion and retention

FireForm provides API endpoints and an optional purge job to manage stored PII.

### Deleting individual records

```bash
# Delete a single form submission (removes DB record + output PDF)
curl -X DELETE http://localhost:8000/api/v1/forms/{submission_id} \
  -H "X-API-Key: your-key"

# Delete a template and all associated submissions
curl -X DELETE http://localhost:8000/api/v1/templates/{template_id} \
  -H "X-API-Key: your-key"
```

### Bulk purge

```bash
# Purge all submissions older than 30 days
curl -X POST "http://localhost:8000/api/v1/forms/purge?days=30" \
  -H "X-API-Key: your-key"
```

### Scheduled retention

Set `RETENTION_PERIOD_DAYS` in `docker/.env.dev` (default: `30`):

```env
RETENTION_PERIOD_DAYS=30
```

A nightly purge (03:00 UTC) is defined but **not started by default**: no compose file or desktop build runs Celery Beat. To enable it, run:

```bash
celery -A app.core.celery:celery_app beat -l info
```

## Access control

Deletion and purge endpoints can be protected by setting an API key:

```env
FIREFORM_API_KEY=your-strong-secret-key
```

When set, all `DELETE` and `POST /purge` requests must include one of:
- **Header:** `X-API-Key: your-strong-secret-key`
- **Bearer token:** `Authorization: Bearer your-strong-secret-key`

Read-only endpoints (list, preview, fill) do **not** require authentication.

## Operator hardening recommendations

- **Filesystem permissions:** restrict access to `data/inputs/` and `data/outputs/` to the application user only (`chmod 700`).
- **Backups:** encrypt any backups containing output PDFs.
- **HTTPS:** deploy behind a reverse proxy (e.g. nginx) with TLS enabled.
- **API key rotation:** rotate `FIREFORM_API_KEY` regularly and never commit it to version control.
- **Retention policy:** set `RETENTION_PERIOD_DAYS` to match the regulations that apply to you (e.g. HIPAA, GDPR, CCPA).

## Do no harm by design

- **Data privacy and security (9A):** with a local model, incident data is processed and stored on the operator's computer, not on servers we run. Cloud providers and online lookups are opt-in, as described above. Operators are responsible for securing local storage; see the hardening recommendations above.
- **Inappropriate content (9B):** FireForm is an internal productivity tool. It has no public social features and does not host user-generated content for others.
- **Protection from harassment (9C):** contributors are expected to follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## Standards and best practices

**Standards:**
- **JSON and UTF-8:** extracted data and templates use JSON with UTF-8 encoding.
- **OpenAPI and REST:** the FastAPI backend serves an OpenAPI description of its REST endpoints at `/docs`.

**Practices:**
- **Community:** a [Code of Conduct](CODE_OF_CONDUCT.md) and [Contribution Guidelines](CONTRIBUTING.md).
- **Lifecycle management:** Git for change management, Semantic Versioning and tagged releases.
- **Interoperability:** open formats (JSON, PDF, SQLite/PostgreSQL), a programmatic API (FastAPI) and declared dependencies (`package.json`, `requirements.txt`).
